from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from sqlalchemy import or_

from app.core.database import SessionLocal
from app.models.note_model import Note
from app.services.markdown_services import render_markdown

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")

@router.get("/", response_class=HTMLResponse)
def home(request: Request):
    db = SessionLocal()

    notes = db.query(Note).all()

    return templates.TemplateResponse(
        request=request,
        name="index.html", 
        context={             
            "notes": notes
        }
    )

@router.get("/notes/create", response_class=HTMLResponse)
def create_note(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="create_note.html",
        context={
            "request": request
        }
    )        

@router.post("/notes/create", response_class=HTMLResponse)
def create_note_post(
    request: Request, 
    title: str = Form(...), 
    category: str = Form(...), 
    tags: str = Form(...),
    content: str = Form(...)
):
    
    db = SessionLocal()

    new_note = Note(title=title, category=category, tags=tags, content=content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return templates.TemplateResponse(
        request=request,
        name="note_detail.html",
        context={
            "request": request,
            "note": new_note,
            "rendered_content": render_markdown(content)
        }
    )

@router.get("/notes/{note_id}", response_class=HTMLResponse)
def note_detail(request: Request, note_id: int):
    db = SessionLocal()

    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        return {"message": "Note not found"}

    rendered_content = render_markdown(note.content)

    return templates.TemplateResponse(
        request=request,
        name="note_detail.html",
        context= 
        {
            "request": request, 
            "note": note,
            "rendered_content": rendered_content
        }
    )

@router.get("/notes/{note_id}/edit", response_class=HTMLResponse)
def edit_note_page(request: Request, note_id: int):

    db = SessionLocal()

    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    return templates.TemplateResponse(
        request=request,
        name="edit_note.html",
        context=
        {
            "request": request,
            "note": note,
        }
    )

@router.post("/notes/{note_id}/edit")
def edit_note(
    note_id: int,
    title: str = Form(...),
    category: str = Form(...),
    tags: str = Form(...),
    content: str = Form(...)):

    db = SessionLocal()

    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    note.title = title
    note.category = category
    note.tags = tags
    note.content = content

    db.commit()

    return RedirectResponse(
        f"/notes/{note_id}",
        status_code= 300
    )

@router.post("/notes/{note_id}/delete")
def delete_note(note_id: int):
    
    db = SessionLocal()

    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    db.delete(note)

    db.commit()

    return RedirectResponse(
        "/",
        status_code = 303
    )

@router.get("/", response_class= HTMLResponse)
def home(request: Request, search: str):
    
    db = SessionLocal()

    query = db.query(Note)

    if search:
        query = query.filter(
            or_(
                Note.title.contains(search),
                Note.content.contains(search),
                Note.category.contains(search),
                Note.tags.contains(search)
            )
        )

    notes = query.all()

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "notes": notes,
            "search": search
        }
    )