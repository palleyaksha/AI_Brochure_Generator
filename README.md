# 🚀 AI Company Brochure Generator

An **AI-powered web application** that analyzes a company's website and automatically generates a **professional company brochure** using a **RAG (Retrieval Augmented Generation) pipeline and Large Language Models**.

The system extracts information from a company website, retrieves relevant content using embeddings and a vector database, and generates a structured brochure that can also be **downloaded as a PDF**.

---

# ✨ Features

* 🌐 Website scraping and crawling
* 🧠 RAG-based information retrieval
* 🔎 Semantic search using embeddings
* ⚡ Vector similarity search with FAISS
* 🤖 LLM-powered brochure generation
* 🖥 Interactive Gradio web interface
* 📄 Download generated brochure as PDF
* 🔄 Streaming AI responses

---

# 🧠 Tech Stack

| Component       | Technology               |
| --------------- | ------------------------ |
| Language        | Python                   |
| UI Framework    | Gradio                   |
| LLM             | Groq – Llama 3.1         |
| Embeddings      | Sentence Transformers    |
| Embedding Model | all-MiniLM-L6-v2         |
| Vector Database | FAISS                    |
| Web Scraping    | BeautifulSoup + Requests |
| PDF Generation  | ReportLab                |

---

# 🏗 Architecture

The system follows a **Retrieval Augmented Generation (RAG)** architecture.

```text
User Input
   ↓
Website Scraper
   ↓
Text Processing & Chunking
   ↓
Embeddings Generation
   ↓
FAISS Vector Database
   ↓
Semantic Retrieval
   ↓
LLM Generation
   ↓
Gradio UI + PDF Export
```

---

# ⚙️ How It Works

### 1️⃣ User Input

User provides:

```
Company Name
Website URL
```

---

### 2️⃣ Website Scraping

The system extracts textual content from the website using **BeautifulSoup**.

---

### 3️⃣ Text Chunking

Website content is split into smaller chunks for efficient processing.

---

### 4️⃣ Embeddings Generation

Each chunk is converted into vector embeddings using:

```
all-MiniLM-L6-v2
```

from **Sentence Transformers**.

---

### 5️⃣ Vector Storage

Embeddings are stored in a **FAISS vector index** for fast similarity search.

---

### 6️⃣ Retrieval (RAG)

The system retrieves the most relevant chunks from the vector database.

---

### 7️⃣ LLM Generation

Retrieved context is sent to the **Groq LLM (Llama 3.1)** which generates a structured brochure.

---

### 8️⃣ PDF Export

The generated brochure can be downloaded as a **PDF file**.

---

# 📂 Project Structure

```text
ai-brochure-generator
│
├── app.py
├── scraper.py
├── rag_utils.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

# 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/ai-brochure-generator
cd ai-brochure-generator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Setup

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

# ▶️ Run the App

```bash
python app.py
```

The Gradio app will start locally.

---

# 🌍 Deployment

The application can be deployed easily on:

* HuggingFace Spaces
* Render
* Railway
* Docker

---

# 📌 Key Concepts Demonstrated

* Retrieval Augmented Generation (RAG)
* Vector databases
* Embeddings & semantic search
* LLM-based content generation
* AI-powered web applications

---
---

# 📸 Screenshots

### 🖥 Application Interface

The user can enter the company name and website URL to generate an AI-powered company brochure.

<img width="1790" height="597" alt="image" src="https://github.com/user-attachments/assets/f62a25d5-b3c7-4e2d-998a-a819f7ca3f26" />

---

### 🤖 Brochure Generation

The system analyzes the website using the RAG pipeline and generates a structured brochure in real-time.

<img width="1860" height="822" alt="image" src="https://github.com/user-attachments/assets/c6155f87-a576-498d-adef-fb261639d837" />

<img width="1822" height="707" alt="image" src="https://github.com/user-attachments/assets/1e205eb9-e92e-482c-af18-e4017863950d" />

---

### 📄 PDF Export

Users can download the generated brochure as a PDF file.

<img width="1871" height="522" alt="image" src="https://github.com/user-attachments/assets/b23cd3ba-ae79-4b9a-8c4f-ad610fbaca9f" />

---

# 👨‍💻 Author

Palle Yaksha Reddy
AIML | AI Engineer
