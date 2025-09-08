import streamlit as st
from ingestion import parse_pdf, parse_markdown, parse_html, chunk_text
from embeddings import get_embeddings
from vector_store import create_index, save_index
from qa import retrieve
import os

st.title("📄 Document Q&A System")

uploaded_file = st.file_uploader("Upload PDF/Markdown/HTML file", type=['pdf', 'md', 'html'])

if uploaded_file is not None:
    file_path = f"data/{uploaded_file.name}"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    if uploaded_file.type == "application/pdf":
        text = parse_pdf(file_path)
    elif uploaded_file.type == "text/markdown":
        text = parse_markdown(file_path)
    else:
        text = parse_html(file_path)

    chunks = chunk_text(text)
    embeddings = get_embeddings(chunks)
    index = create_index(embeddings)
    save_index(index)

    st.session_state['chunks'] = chunks
    st.success("Document processed!")

if 'chunks' in st.session_state:
    query = st.text_input("Ask a question")
    if query:
        results = retrieve(query, st.session_state['chunks'])
        st.write("### Answer:")
        st.write(results[0] if results else "No answer found.")
        st.write("### Supporting references:")
        for res in results:
            st.write(f"- {res[:200]}...")
