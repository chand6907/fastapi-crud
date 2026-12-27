# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()


# class HealthResponse(BaseModel):
#     status: str
#     message: str


# @app.get("/health", response_model=HealthResponse)
# def health():
#     return HealthResponse(status="ok", message="Server is running")

# from fastapi import FastAPI
# from pydantic import BaseModel, Field
# from fastapi import FastAPI, HTTPException

# app = FastAPI()


# class HealthResponse(BaseModel):
#     status: str
#     message: str


# class NoteCreate(BaseModel):
#     title: str = Field(min_length=1, max_length=50)
#     priority: int = Field(ge=1, le=5)


# class NoteResponse(BaseModel):
#     id: int
#     title: str
#     priority: int

# class NoteUpdate(BaseModel):
#     title: str | None = Field(default=None, min_length=1, max_length=50)
#     priority: int | None = Field(default=None, ge=1, le=5)


# notes_db: list[NoteResponse] = []


# @app.get("/health", response_model=HealthResponse)
# def health():
#     return HealthResponse(status="ok", message="Server is running")


# @app.post("/notes", response_model=NoteResponse, status_code=201)
# def create_note(note: NoteCreate):
#     created = NoteResponse(
#         id=len(notes_db) + 1,
#         title=note.title,
#         priority=note.priority,
#     )
#     notes_db.append(created)
#     return created

# @app.get("/notes", response_model=list[NoteResponse])
# def list_notes():
#     return notes_db

# @app.get("/notes/{note_id}", response_model=NoteResponse)
# def get_note(note_id: int):
#     for note in notes_db:
#         if note.id == note_id:
#             return note
#     raise HTTPException(status_code=404, detail="Note not found")

# @app.delete("/notes/{note_id}", status_code=204)
# def delete_note(note_id: int):
#     for i, note in enumerate(notes_db):
#         if note.id == note_id:
#             notes_db.pop(i)
#             return
#     raise HTTPException(status_code=404, detail="Note not found")

# @app.patch("/notes/{note_id}", response_model=NoteResponse)
# def update_note(note_id: int, updates: NoteUpdate):
#     for note in notes_db:
#         if note.id == note_id:
#             if updates.title is not None:
#                 note.title = updates.title
#             if updates.priority is not None:
#                 note.priority = updates.priority
#             return note
#     raise HTTPException(status_code=404, detail="Note not found")
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API", version="0.1.0")


class HealthResponse(BaseModel):
    status: str
    message: str


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    priority: int = Field(ge=1, le=5)


class NoteUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=50)
    priority: int | None = Field(default=None, ge=1, le=5)


class NoteResponse(BaseModel):
    id: int
    title: str
    priority: int


notes_db: list[NoteResponse] = []


@app.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(status="ok", message="Server is running")


@app.post("/notes", response_model=NoteResponse, status_code=201)
def create_note(note: NoteCreate):
    created = NoteResponse(
        id=len(notes_db) + 1,
        title=note.title,
        priority=note.priority,
    )
    notes_db.append(created)
    return created


@app.get("/notes", response_model=list[NoteResponse])
def list_notes():
    return notes_db


@app.get("/notes/{note_id}", response_model=NoteResponse)
def get_note(note_id: int):
    for note in notes_db:
        if note.id == note_id:
            return note
    raise HTTPException(status_code=404, detail="Note not found")


@app.patch("/notes/{note_id}", response_model=NoteResponse)
def update_note(note_id: int, updates: NoteUpdate):
    for note in notes_db:
        if note.id == note_id:
            if updates.title is not None:
                note.title = updates.title
            if updates.priority is not None:
                note.priority = updates.priority
            return note
    raise HTTPException(status_code=404, detail="Note not found")


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    for i, note in enumerate(notes_db):
        if note.id == note_id:
            notes_db.pop(i)
            return
    raise HTTPException(status_code=404, detail="Note not found")

@app.get("/")
def root():
    return {"status": "ok", "docs": "/docs"}