AI Interview Preparation Helper Bot
Overview:
AI Interview Preparation Helper Bot is a web application that generates interview questions based on a selected topic, difficulty level, and question type. The application uses Streamlit for the frontend, FastAPI for the backend, and Groq LLM APIs for intelligent question generation.
Features:
Generate exactly 20 interview questions.
Supports multiple topics such as Python, Java, SQL, Machine Learning, and more.
Difficulty levels:
Easy
Medium
Advanced
Question categories:
MCQ
Theory Questions
Coding Questions
Clean Streamlit user interface.
Fast API-powered backend.
Uses Llama 3.3 70B Versatile model through Groq API.
Tech Stack:
Frontend
Streamlit
Requests
Backend
FastAPI
OpenAI Python SDK
Groq API
AI Model
llama-3.3-70b-versatile
Architecture:

+----------------------+
|      Streamlit UI    |
|  (Frontend Client)   |
+----------+-----------+
           |
           | HTTP POST Request
           v
+----------------------+
|      FastAPI API     |
|      (Backend)       |
+----------+-----------+
           |
           | Prompt Request
           v
+----------------------+
|      Groq API        |
| llama-3.3-70b Model  |
+----------+-----------+
           |
           | Generated Questions
           v
+----------------------+
|      FastAPI API     |
+----------+-----------+
           |
           | JSON Response
           v
+----------------------+
|      Streamlit UI    |
| Displays Questions   |
+----------------------+
API Endpoint
POST /generate

Request:

{
  "prompt": "Generate interview questions"
}

Response:

{
  "object": "[...]"
}
Installation:
Clone Repository
git clone https://github.com/your-username/ai-interview-helper-bot.git
cd ai-interview-helper-bot
Install Dependencies
pip install -r requirements.txt
Configure Environment Variables:
Create a .env file:
GROQ_AP_KEY=your_groq_api_key
Run Backend:
uvicorn backend:app --reload
Run Frontend:
streamlit run frontend.py
conclusion:
The AI Interview Preparation Helper Bot helps users generate interview questions quickly based on selected topics, difficulty levels, and question types. By combining Streamlit, FastAPI, and Groq LLM, the system provides an easy and efficient way to prepare for interviews. The project demonstrates how AI can be used to improve learning and interview preparation.


