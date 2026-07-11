# 💰 AI Financial Assistant

An AI-powered Financial Assistant that answers financial questions using **Retrieval-Augmented Generation (RAG)**. The application fetches live financial news, generates semantic embeddings, stores them in **Qdrant Vector Database**, and uses **Groq Llama 3** to provide context-aware responses through a **FastAPI** backend and **Streamlit** frontend.

---

## 🚀 Features

- 📰 Fetches latest financial news using NewsAPI
- 🧹 Cleans and preprocesses financial articles
- 🧠 Generates embeddings using Sentence Transformers
- 📚 Stores embeddings in Qdrant Vector Database
- 🔍 Semantic search for relevant financial news
- 🤖 AI-powered question answering using Groq Llama 3
- ⚡ FastAPI REST API
- 💬 Streamlit Chat Interface
- ⏰ Automatic news update scheduler
- 🔐 Environment variable support using `.env`

---

## 🏗️ Architecture

```
                    User
                      │
                      ▼
              Streamlit Frontend
                      │
                      ▼
               FastAPI Backend
                      │
                      ▼
          Retrieval-Augmented Generation
             ┌──────────┴──────────┐
             ▼                     ▼
      Qdrant Vector DB       Groq Llama 3
             ▲
             │
      Sentence Transformers
             ▲
             │
     Financial News Articles
             ▲
             │
          NewsAPI
```

---

## 📂 Project Structure

```
AI_LLM_Financial_Assistant/
│
├── backend/
│   ├── main.py
│   └── rag.py
│
├── data/
│   ├── news_fetch.py
│   ├── preprocess.py
│   ├── financial_news.json
│   └── cleaned_financial_news.json
│
├── embeddings/
│   ├── create_embeddings.py
│   └── embedded_news.json
│
├── frontend/
│   └── app.py
│
├── llm/
│   └── groq_client.py
│
├── vector_db/
│   ├── qdrant_manager.py
│   └── search.py
│
├── scheduler.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| LLM | Groq Llama 3 |
| Embeddings | Sentence Transformers |
| Vector Database | Qdrant |
| AI Technique | Retrieval-Augmented Generation (RAG) |
| Scheduler | Python Scheduler |
| API | NewsAPI |

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI_LLM_Financial_Assistant.git

cd AI_LLM_Financial_Assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file.

```
NEWS_API_KEY=YOUR_NEWS_API_KEY

GROQ_API_KEY=YOUR_GROQ_API_KEY

QDRANT_URL=YOUR_QDRANT_URL

QDRANT_API_KEY=YOUR_QDRANT_API_KEY
```

---

## ▶️ Run the Scheduler

```bash
python scheduler.py
```

This automatically:

- Fetches latest financial news
- Cleans articles
- Generates embeddings
- Updates the Qdrant database

---

## ▶️ Run FastAPI

```bash
uvicorn backend.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

## ▶️ Run Streamlit

```bash
streamlit run frontend/app.py
```

Open

```
http://localhost:8501
```

---

## 💬 Example Questions

- Tell me about HFCL.
- What is happening in the financial market?
- Latest banking news.
- Explain the latest economy updates.
- Which companies are in today's financial news?

---

## 📸 Screenshots

### Streamlit Chat

> Add a screenshot here

```
screenshots/chat_ui.png
```

### Swagger API

> Add a screenshot here

```
screenshots/swagger.png
```

---

## 📈 Future Improvements

- LangChain integration
- Bytewax streaming pipeline
- QLoRA fine-tuning
- Docker support
- CI/CD with GitHub Actions
- Conversation memory
- Source citations in responses
- Multi-language support

---

## 👨‍💻 Author

**Krishna Shrangare**

- GitHub: https://github.com/krish-coder2003
- LinkedIn: https://www.linkedin.com/in/krishna-shrangare-684952237/

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.