from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import database
import crud
import schemas
import models   # ← REQUIRED

router = APIRouter(prefix="/todos", tags=["Todos"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def list_todos(db: Session = Depends(get_db)):
    return crud.get_todos(db)

@router.post("/")
def add_todo(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    return crud.create_todo(db, todo)

@router.put("/{todo_id}")
def mark_todo_done(todo_id: int, db: Session = Depends(get_db)):
    return crud.mark_done(db, todo_id)

@router.put("/update/{todo_id}")
def update_todo(todo_id: int, todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    db_todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not db_todo:
        return {"error": "Todo not found"}

    db_todo.name = todo.name
    db_todo.date = todo.date
    db_todo.status = todo.status

    db.commit()
    db.refresh(db_todo)
    return db_todo

@router.post("/create")
def create(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    new_todo = models.Todo(
        name=todo.name,
        date=todo.date,
        status=todo.status
    )
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo