# 📄 Document Q&A System (RAG-based)

A lightweight, end-to-end document ingestion and question-answering system using Retrieval-Augmented Generation (RAG). Users can upload PDFs, Notion exports (Markdown, HTML), or wiki pages (Markdown, HTML), and ask questions in natural language. The system extracts text, chunks it, generates embeddings, and retrieves relevant context to answer queries using vector search.

---

## 🚀 Features

✔ Upload PDF, Markdown, and HTML files  
✔ Extract and clean text from multi-page documents  
✔ Chunk text into manageable pieces  
✔ Generate vector embeddings using SentenceTransformers  
✔ Store and search using FAISS vector database  
✔ Retrieve top-k relevant chunks and answer questions  
✔ Simple and interactive web interface with Streamlit  

---

## 📂 Tech Stack

**Document Parsing:**  
- `pdfplumber`, `markdown`, `html2text`, `beautifulsoup4`, `readability-lxml`

**Embedding & Vector Storage:**  
- `sentence-transformers`, `faiss-cpu`, `numpy`

**Web Framework:**  
- `streamlit`

---

## ⚙ Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/SanjanaGanachar/Document-Q-A-System.git
    cd document-qa
    ```

2. Install the required packages:
    ```bash
    pip install streamlit pdfplumber markdown html2text numpy faiss-cpu beautifulsoup4 readability-lxml sentence-transformers
    ```

3. Run the app:
    ```bash
    streamlit run app.py
    ```

---

## 📂 Usage

1. Upload a PDF, Markdown, or HTML file.  
2. The system will parse, chunk, and index the document.  
3. Ask questions in the input box.  
4. View the answers along with supporting references.

---

## 📈 Future Improvements

✅ Add multi-document support  
✅ Implement OpenAI API for improved responses  
✅ Export Q&A sessions as PDF or Markdown  
✅ Add user authentication and session management  


