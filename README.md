# AI Resume Screening Assistant using RAG and Gemini

## Overview

This project is an AI-powered Resume Screening Assistant built using Retrieval-Augmented Generation (RAG), Gemini 3 Flash, FastAPI, SQLite, and Streamlit.

The application enables recruiters and hiring teams to search, analyze, and interact with multiple resumes using natural language queries.

### Key Capabilities

* Resume ingestion from PDF documents
* Resume chunking and embedding generation
* Semantic search using vector similarity
* Candidate filtering by skills and experience
* Gemini-powered question answering
* Persistent chat history
* Analytics dashboard with Streamlit

---

## Features

### Authentication

* Secure login system
* User session management
* Persistent user accounts stored in SQLite

### Resume Processing

* PDF resume ingestion
* Automatic text extraction
* Document chunking
* Vector embedding generation

### RAG Pipeline

* Semantic search
* Context retrieval
* Gemini-powered response generation
* Multi-document question answering

### Candidate Screening

* Skill-based candidate search
* Experience-based filtering
* Resume querying using natural language

### Analytics Dashboard

* Total resumes uploaded
* Total chunks indexed
* Total users
* Total chats
* Total messages
* Skills distribution
* Resume source analytics
* Candidate search dashboard
* Application metrics monitoring

---

## Architecture

```text
PDF Resumes
     │
     ▼
PDF Text Extraction
     │
     ▼
Document Chunking
     │
     ▼
Gemini Embeddings
     │
     ▼
SQLite Database
     │
     ▼
Similarity Search
     │
     ▼
Relevant Resume Chunks
     │
     ▼
Gemini 3 Flash
     │
     ▼
Generated Response
```

---

## Technology Stack

### Backend

* Python
* FastAPI
* SQLAlchemy
* SQLite

### Generative AI

* Gemini 3 Flash
* Gemini Embeddings
* Retrieval-Augmented Generation (RAG)

### Frontend

* HTML
* CSS
* JavaScript
* Jinja2 Templates

### Dashboard

* Streamlit
* Pandas

### Document Processing

* PyPDF

---

## Project Structure

```text
AI-Resume-Screening-Assistant/

├── app/
│   ├── config.py
│   ├── db.py
│   ├── main.py
│   ├── models.py
│   ├── rag.py
│   └── security.py
│
├── scripts/
│   ├── ingest_data.py
│   ├── seed_metrics.py
│   └── seed_user.py
│
├── data/
│
├── templates/
│   ├── login.html
│   └── chat.html
│
├── static/
│
├── streamlit_dashboard.py
│
├── requirements.txt
│
└── README.md
```

---

## Installation

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root directory.

```env
APP_NAME=RAG Chatbot

APP_HOST=0.0.0.0
APP_PORT=8000

DATABASE_URL=sqlite:///./local.db

GOOGLE_API_KEY=YOUR_GEMINI_API_KEY

GEMINI_MODEL=gemini-3-flash-preview

RAG_TOP_K=4
```

---

## Create User

Before starting the application, create a user account.

```bash
python -m scripts.seed_user --username your_username --password "your_password" --full-name "Your Name"
```

Example:

```bash
python -m scripts.seed_user --username rakesh --password "rakesh123" --full-name "P Venkata Rakesh"
```

After successful execution, use the same credentials to log in to the application.

---

## Resume Ingestion

Place PDF resumes inside:

```text
data/
```

Run:

```bash
python -m scripts.ingest_data
```

Expected Output:

```text
Ingestion complete. Indexed resumes successfully.
```

---

## Seed Dashboard Metrics

Populate the database with sample metrics for the Streamlit dashboard.

```bash
python -m scripts.seed_metrics
```

---

## Application Setup Flow

1. Configure environment variables
2. Create a user account using `seed_user.py`
3. Ingest resumes using `ingest_data.py`
4. Seed dashboard metrics using `seed_metrics.py`
5. Start the FastAPI application
6. Start the Streamlit dashboard
7. Log in using the created credentials

---

## Run FastAPI Application

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## Run Streamlit Dashboard

```bash
streamlit run streamlit_dashboard.py
```

Open:

```text
http://localhost:8501
```

---

## Example Questions

* List all candidates
* Who knows Python?
* Who has SQL skills?
* Who has Machine Learning experience?
* Which candidates have AWS knowledge?
* Show candidates with Data Science skills
* Find candidates with relevant experience in AI/ML
* Which candidate is best suited for a Python Developer role?
* List candidates with strong analytical skills

---

## Dashboard Features

* Total Resumes Uploaded
* Total Chunks Indexed
* Total Users
* Total Chats
* Total Messages
* Resume Search
* Skills Distribution
* Resume Source Analytics
* Metrics Dashboard

---

## Future Enhancements

* PostgreSQL + pgvector
* ChromaDB Integration
* Pinecone Integration
* Resume Ranking
* Job Description Matching
* ATS Score Generation
* Docker Deployment
* Cloud Deployment

---

## Author

**P Venkata Rakesh**

Computer Science Engineer | AI/ML Engineer | Generative AI Enthusiast
