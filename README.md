# 🛒 NimbusCart Policy Assistant

An AI-powered Retrieval-Augmented Generation (RAG) chatbot that answers customer questions based on NimbusCart's company policy documents. The chatbot retrieves the most relevant policy content using **Sentence Transformers** and **FAISS**, then generates accurate responses using the **Groq LLM API**.

---

## 📌 Features

- 📄 Reads multiple PDF policy documents
- 🧠 Embedding-based semantic search using Sentence Transformers
- ⚡ Fast vector retrieval with FAISS
- 🤖 AI-powered answers using Groq LLM
- 💬 Modern Streamlit chat interface
- 📂 Displays the source document
- 📊 Shows retrieval similarity score
- 🔍 Expandable retrieved context
- 🚫 Prevents hallucination by answering only from retrieved policy content

---

## 📁 Project Structure

```text
NimbusCart-Chatbot/
│
├── app.py                  # Streamlit application
├── pdf_loader.py           # PDF loading and text extraction
├── search.py               # Embedding generation and FAISS retrieval
├── llm.py                  # Groq API integration
├── requirements.txt
├── .env
├── README.md
│
└── docs/
    ├── 01_Refund_Policy.pdf
    ├── 02_Shipping_Delivery_Policy.pdf
    ├── 03_Privacy_Policy.pdf
    ├── 04_Account_Cancellation_Policy.pdf
    └── 05_Warranty_Policy.pdf
```

---

# 🚀 How It Works

The application follows a Retrieval-Augmented Generation (RAG) pipeline.

```
                User Question
                      │
                      ▼
             Streamlit Web UI
                      │
                      ▼
        SentenceTransformer Embedding
                      │
                      ▼
             FAISS Vector Search
                      │
          Most Relevant Paragraph
                      │
                      ▼
                 Groq LLM API
                      │
                      ▼
          AI-generated Answer
                      │
                      ▼
     Source Document + Similarity Score
```

---

# ⚙️ Technologies Used

- Python
- Streamlit
- PyPDF2
- Sentence Transformers
- FAISS
- Groq API
- NumPy
- python-dotenv

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/NimbusCart-Chatbot.git

cd NimbusCart-Chatbot
```

Create a virtual environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure API Key

Create a `.env` file.

```text
GROQ_API_KEY=your_groq_api_key
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

The application will automatically open in your browser.

---

# 💡 Example Questions

### Refund Policy

> How long do I have to request a refund?

---

### Shipping Policy

> Do you offer same-day international shipping?

---

### Warranty Policy

> How long is the warranty?

---

### Privacy Policy

> What information do you collect?

---

### Cancellation Policy

> Can I reactivate my account?

---

# 🧠 Retrieval Method

Instead of traditional keyword matching, this project uses **semantic search**.

1. PDF documents are loaded.
2. Text is split into smaller chunks.
3. Each chunk is converted into dense embeddings using Sentence Transformers.
4. FAISS indexes the embeddings.
5. User queries are embedded into the same vector space.
6. FAISS retrieves the most semantically similar chunk.
7. The retrieved context is sent to the Groq LLM.
8. The LLM generates an answer using only the retrieved context.

This significantly improves retrieval quality compared to keyword-based search.

---

# 📊 Tech Stack

| Component | Technology |
|------------|------------|
| Frontend | Streamlit |
| PDF Parsing | PyPDF2 |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| LLM | Groq |
| Language | Python |

---

# 📷 Application Preview

```
🛒 NimbusCart Policy Assistant

Ask your question...

──────────────────────────────────

👤
Do you offer same-day international shipping?

🤖
No. Same-day or express international shipping is not available.

📄 Source
02_Shipping_Delivery_Policy.pdf

🎯 Similarity Score
0.91

▼ Retrieved Context
...
```

---

# 🎯 Future Improvements

- Conversation memory
- Multiple document retrieval
- Hybrid search (BM25 + Embeddings)
- PDF upload support
- Citation highlighting
- Docker deployment
- LangChain integration
- ChromaDB / Pinecone support

---

# 📚 Learning Objectives

This project demonstrates:

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Embedding Models
- Vector Databases
- Prompt Engineering
- Streamlit Application Development
- LLM API Integration

---

# 👨‍💻 Author

**Abrar Rakin**

Junior AI Developer Assignment in JVAI

GitHub: https://github.com/A-Rakin

---

# ⭐ If you found this project useful, consider giving it a star!

<img width="1000" height="518" alt="image" src="https://github.com/user-attachments/assets/3c4935bf-ffb3-4b90-969f-1ebaaf99b7bc" />

