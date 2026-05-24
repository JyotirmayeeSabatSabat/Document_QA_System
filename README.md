# AI Operations Copilot

## Overview
AI Operations Copilot is a prototype project designed to help IT operations teams monitor and analyze operational incidents.

The project exposes operational issue data through API endpoints and serves as the foundation for future AI-assisted operational analytics.

## Technologies Used
- Python
- FastAPI
- Pandas
- Ollama

## Installation

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python -m uvicorn app:app --reload
```

## API Endpoints

### Home
http://127.0.0.1:8000

### Issues
http://127.0.0.1:8000/issues

## Future Improvements
- LLM integration
- Semantic search
- Vector database
- AI-powered operational analysis