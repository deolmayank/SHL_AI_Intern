# SHL AI Assessment Recommendation Assistant

## Project Overview

This project is an AI-powered SHL Assessment Recommendation Assistant developed as part of the SHL AI Internship Assessment.

The assistant recommends the most relevant SHL assessments based on a user's hiring requirements, job role, required skills, experience level, and technologies. It only recommends assessments available in the SHL product catalog.

---

## Features

- AI-powered assessment recommendation
- FastAPI REST API
- SHL product catalog search
- Intelligent keyword-based ranking
- Clarification questions for vague queries
- Returns top matching assessments
- Uses Groq Llama 3.3 70B model
- JSON API responses

---

## Tech Stack

- Python 3.13
- FastAPI
- Groq API
- Python Dotenv
- Uvicorn

---

## Project Structure

```
SHL_AI_Intern/
│
├── app.py
├── chat_service.py
├── catalog_loader.py
├── catalog_search.py
├── catalog.json
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Go to project directory

```bash
cd SHL_AI_Intern
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file.

```
GROQ_API_KEY=your_api_key_here
```

---

## Run the Project

```bash
python -m uvicorn app:app --reload
```

API will run at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### POST /chat

Request

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Java Backend Developer with Spring Boot and SQL"
    }
  ]
}
```

Example Response

```json
{
  "reply": "Recommended assessments...",
  "recommendations": [
    {
      "name": "Java Frameworks (New)"
    }
  ],
  "end_of_conversation": false
}
```

---

## Recommendation Logic

The assistant:

- Searches the SHL catalog
- Scores assessments using keyword relevance
- Prioritizes assessment name matches
- Considers skills, description and job level
- Sends the best matching assessments to the LLM
- Returns the final ranked recommendations

---

## Assumptions

- Recommendations are restricted to assessments available in the provided SHL catalog.
- The assistant never invents assessment names.
- Vague user queries trigger clarification questions.
- Maximum five recommendations are returned.

---

## Future Improvements

- Semantic search using Sentence Transformers
- Vector database integration
- Multi-turn conversation memory
- Better ranking using embeddings
- Deployment on Render or Railway

---

## Author

**Mayank Deol**