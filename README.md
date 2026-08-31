# Enterprise Knowledge Copilot

An agentic enterprise knowledge assistant built using LangChain, RAG,
Google Gemini, ChromaDB, tool calling, and FastAPI.

## Features

- Document ingestion
- Text chunking
- Semantic search using embeddings
- ChromaDB vector store
- Retrieval-Augmented Generation (RAG)
- Google Gemini LLM
- Tool integration
- Tool calling
- Source-grounded answers
- FastAPI REST API
- Swagger API documentation
- Structured responses

## Architecture

User
  |
  v
FastAPI
  |
  v
Agent
  |
  +----> Retriever ----> ChromaDB
  |
  +----> Tools
  |
  v
Google Gemini
  |
  v
Answer + Sources

## Tech Stack

- Python
- LangChain
- Google Gemini
- ChromaDB
- FastAPI
- Pydantic
- Vector Embeddings

## Project Structure

enterprise-knowledge-copilot/
│
├── app/
│   ├── config.py
│   ├── ingest.py
│   ├── rag.py
│   ├── tools.py
│   ├── agent.py
│   └── main.py
│
├── data/
│   ├── leave_policy.txt
│   ├── reimbursement_policy.txt
│   ├── wfh_policy.txt
│   └── employee_handbook.txt
│
├── evaluation/
│   └── questions.json
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

## Setup

### 1. Clone the repository

git clone YOUR_REPOSITORY_URL

cd enterprise-knowledge-copilot

### 2. Create virtual environment

python -m venv myenv

### 3. Activate environment

Windows:

myenv\Scripts\activate

### 4. Install dependencies

pip install -r requirements.txt

### 5. Configure API key

Create a `.env` file:

GOOGLE_API_KEY=your_api_key_here

### 6. Build the vector database

python -m app.ingest

### 7. Start the API

uvicorn app.main:app --port 8001

### 8. Open Swagger

http://127.0.0.1:8001/docs

## Example Request

POST /ask

{
    "question": "How many paid leave days do employees receive?"
}

## Example Response

{
    "answer": "Employees receive 24 paid leave days per calendar year.",
    "sources": [
        {
            "source": "data/leave_policy.txt"
        }
    ]
}

## Future Improvements

- LangGraph-based agent workflow
- Conversation memory
- Query rewriting
- Hybrid search
- Reranking
- RAG evaluation
- Observability
- Docker deployment
- Cloud deployment