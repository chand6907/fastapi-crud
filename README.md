# FastAPI Notes & Health Service (Day 1)

A starter FastAPI service built with `fastapi[standard]` and Pydantic v2 models, including a `/health` probe, interactive Swagger docs, and in-memory CRUD endpoints for notes.

## Run Locally

```bash
pip install "fastapi[standard]"
fastapi dev main.py