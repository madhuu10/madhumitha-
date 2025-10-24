# ChatGPT RAG Assistant - README Notebook

This notebook contains the README content for the `chatgpt_rag_full_project` in an organized, readable format.

---

## 1. Overview
A ChatGPT-like full-stack application with user authentication, chat history, and a prototype Retrieval-Augmented Generation (RAG) system. Users can upload documents and ask questions about their contents.

## 2. Features
- User Signup/Login (JWT authentication)
- Chat threads with message history
- Document upload & retrieval-based Q&A
- Persistent chat storage (SQLite)
- Clean code (Google Python Style Guide, pylint > 8)
- Basic Django tests included

## 3. Architecture
```
chatgpt_rag_full_project/
│
├── backend/
│   ├── manage.py
│   ├── core/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── tests.py
│   ├── settings.py
│   ├── requirements.txt
│   └── README.md
│
├── client/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/
│   │   └── pages/
│   ├── package.json
│   └── vite.config.js
│
├── db.sqlite3
└── README.md
```

## 4. Installation Guide

### 4.1 Clone or Unzip the Project
```bash
unzip chatgpt_rag_full_project.zip
cd chatgpt_rag_full_project
```

### 4.2 Backend Setup (Django)
#### Create Virtual Environment
```bash
python -m venv venv
```

#### Activate Environment
Windows:
```bash
venv\Scripts\activate
```
macOS/Linux:
```bash
source venv/bin/activate
```

#### Install Dependencies
```bash
pip install -r requirements.txt
```

#### Run Migrations
```bash
python manage.py migrate
```

#### Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

#### Run Development Server
```bash
python manage.py runserver
```
Backend runs on `http://127.0.0.1:8000`

### 4.3 Frontend Setup (React + Vite)
```bash
cd client
npm install
npm run dev
```
Frontend runs on `http://localhost:5173`

## 5. How to Use
1. Run both backend and frontend.
2. Open the frontend (`http://localhost:5173`).
3. Sign up or login.
4. Upload a document (e.g., `.txt` or `.pdf`).
5. Type a question — the assistant answers from your data.
6. Chats are saved; you can return and continue any thread.

## 6. Tests
Run backend tests:
```bash
python manage.py test
```

Check code quality:
```bash
pylint core/ --score=y
```
Ensure score ≥ 8.

## 7. Future Enhancements
- Integrate LangChain + Chroma for true vector-based RAG
- Use OpenAI GPT-4 / Claude / Gemini for LLM responses
- Add Docker Compose for easy full-stack deployment
- Integrate Redis + Celery for async document processing
- Host on Render / AWS / Azure / Railway

## 8. Authors
Madhumitha Arun

## 9. License
MIT License