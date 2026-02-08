# Converso - Conversational AI chat

A full-stack chatbot application using Google's Gemini API with conversation persistence.

## Tech Stack

- **Frontend**: React
- **Backend**: FastAPI + LangGraph
- **LLM**: Google Gemini API

## Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Add your Gemini API key to .env
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm start
```

## Features

- Real-time chat interface
- Session-based conversation history
- Stateful conversation management with LangGraph

## Environment Variables

Create a `.env` file in the `backend` directory:

```
GEMINI_API_KEY=your_api_key_here
```