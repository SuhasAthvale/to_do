from sqlalchemy.orm import Session
import models
import schemas

def get_todos(db: Session):
    return db.query(models.Todo).all()

def create_todo(db: Session, todo: schemas.TodoCreate):
    new_todo = models.Todo(
        name=todo.name,
        date=todo.date,
        status=todo.status
    )
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

def mark_done(db: Session, todo_id: int):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo:
        todo.status = "Done"
        db.commit()
        db.refresh(todo)
    return todo