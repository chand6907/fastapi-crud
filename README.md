# FastAPI Notes & Health Service

A containerized FastAPI service built with `fastapi[standard]` and Pydantic v2 models, featuring a `/health` probe, interactive Swagger UI docs, and in-memory CRUD endpoints for notes.

## Live Demo
- **API Base:** https://fastapi-crud-zjte.onrender.com
- **Interactive Docs (Swagger UI):** https://fastapi-crud-zjte.onrender.com/docs
- **Health Check:** https://fastapi-crud-zjte.onrender.com/health

*(Note: Hosted on Render's free tier; the first request after inactivity may take 30–60 seconds to wake up.)*

## Run Locally
```bash
pip install -r requirements.txt
uvicorn main:app --reload
