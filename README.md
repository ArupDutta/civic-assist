# Civic Assist

AI-powered citizen complaint management system that enables citizens to report civic issues through a conversational interface.

Civic Assist combines **Large Language Models (LLMs)** with a structured conversation workflow to simplify complaint registration. Instead of filling long forms, citizens interact naturally with an AI assistant, which gradually collects all required information—including category, location, image, and description—and creates a structured complaint.

---

## Features

* 🤖 AI-powered conversational complaint registration
* 🧠 Intent detection using LLMs with keyword-based fallback
* 💬 Guided multi-step conversation workflow using LangGraph
* 📷 Image upload support
* 📍 GPS location collection
* 🗂 Automatic complaint categorization
* 💾 Persistent complaint storage using SQLAlchemy
* 📑 Swagger/OpenAPI documentation
* 📝 Structured logging
* 🛡 Centralized exception handling
* 🐳 Docker support

---

## Technology Stack

### Backend

* FastAPI
* LangGraph
* LangChain
* OpenAI GPT
* SQLAlchemy
* Pydantic
* SQLite
* Docker

### Frontend

* React
* TypeScript
* Vite
* Axios

---

## Project Structure

```
civic-assist/
│
├── civic-assist-backend/
│   ├── app/
│   │   ├── api/
│   │   ├── graph/
│   │   ├── repositories/
│   │   ├── services/
│   │   ├── schemas/
│   │   ├── models/
│   │   ├── middleware/
│   │   ├── logging.py
│   │   ├── config.py
│   │   └── main.py
│   │
│   ├── uploads/
│   ├── Dockerfile
│   └── requirements.txt
│
├── civic-assist-frontend/
│   ├── src/
│   ├── Dockerfile
│   └── package.json
│
└── README.md
```

---

## Architecture

```
Citizen
      │
      ▼
React Frontend
      │
      ▼
FastAPI Backend
      │
      ▼
LangGraph Conversation Engine
      │
      ├── LLM Classification
      ├── Workflow Management
      ├── Complaint Validation
      └── Repository Layer
               │
               ▼
          SQLite Database
```

---

## Local Setup

### Clone Repository

```bash
git clone <repository-url>
cd civic-assist
```

---

### Backend

```bash
cd civic-assist-backend

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file:

```env
DATABASE_URL=sqlite:///./civic_assist.db
OPENAI_API_KEY=your_openai_api_key
LLM_MODEL=gpt-4.1-mini
UPLOAD_FOLDER=uploads
DEFAULT_CATEGORY=Other
LOG_LEVEL=INFO
```

Run the backend:

```bash
python -m uvicorn app.main:app --reload
```

Backend URL:

```
http://localhost:8000
```

Swagger UI:

```
http://localhost:8000/docs
```

---

### Frontend

```bash
cd civic-assist-frontend

npm install

npm run dev
```

Frontend URL:

```
http://localhost:5173
```

---

## Docker

Build Backend

```bash
docker build -t civic-assist-backend ./civic-assist-backend
```

Build Frontend

```bash
docker build -t civic-assist-frontend ./civic-assist-frontend
```

---

## API Endpoints

| Method | Endpoint               | Description            |
| ------ | ---------------------- | ---------------------- |
| POST   | `/api/chat`            | Continue conversation  |
| POST   | `/api/upload`          | Upload complaint image |
| POST   | `/api/complaints`      | Create complaint       |
| GET    | `/api/complaints`      | Get all complaints     |
| GET    | `/api/complaints/{id}` | Get complaint by ID    |
| GET    | `/health`              | Health check           |

---

## Current Capabilities

* Conversation-driven complaint registration
* Complaint categorization
* Image upload
* GPS location support
* Complaint persistence
* Structured backend architecture
* Repository pattern
* Production-ready configuration management
* Dockerized application

---

## Planned Enhancements

* Redis-backed conversation persistence
* PostgreSQL support
* Authentication & authorization
* Complaint dashboard
* Admin portal
* Notification service
* Analytics & reporting
* Cloud object storage for images
* CI/CD pipeline
* Automated testing

---

## License

This project is intended for educational, demonstration, and portfolio purposes.
