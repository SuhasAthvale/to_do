from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import database
import crud
import schemas

router = APIRouter(prefix=todos, tags=[Todos])

def get_db()
    db = database.SessionLocal()
    try
        yield db
    finally
        db.close()

@router.get()
def list_todos(db Session = Depends(get_db))
    return crud.get_todos(db)

@router.post()
def add_todo(todo schemas.TodoCreate, db Session = Depends(get_db))
    return crud.create_todo(db, todo)

@router.put({todo_id})
def mark_todo_done(todo_id int, db Session = Depends(get_db))
    return crud.mark_done(db, todo_id)