from fastapi import FastAPI, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
import models
import database
from routers import todo

app = FastAPI()

# Database dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Home page with editable HTML table + Add form
@app.get("/", response_class=HTMLResponse)
def home(db: Session = Depends(get_db)):
    todos = db.query(models.Todo).all()

    html = """
    <h2>Add New Todo</h2>

    <label>Name:</label>
    <input type="text" id="new_name">

    <label>Date:</label>
    <input type="text" id="new_date">

    <label>Status:</label>
    <input type="text" id="new_status">

    <button onclick="addTodo()">Add</button>

    <hr>

    <h2>Todo List</h2>
    <table border="1" cellpadding="8" style="width: 100%; border-collapse: collapse;">
        <tr>
            <th style="width: 10%;">ID</th>
            <th style="width: 30%;">Name</th>
            <th style="width: 30%;">Date</th>
            <th style="width: 30%;">Status</th>
            <th style="width: 10%;">Action</th>
        </tr>
    """

    for t in todos:
        html += f"""
        <tr id="row-{t.id}">
            <td>{t.id}</td>
            <td contenteditable="true" id="name-{t.id}">{t.name}</td>
            <td contenteditable="true" id="date-{t.id}">{t.date}</td>
            <td contenteditable="true" id="status-{t.id}">{t.status}</td>
            <td>
                <button onclick="saveRow({t.id})">Save</button>
            </td>
        </tr>
        """

    html += """
    </table>

    <script>
    async function addTodo() {
        const name = document.getElementById("new_name").value;
        const date = document.getElementById("new_date").value;
        const status = document.getElementById("new_status").value;

        const body = {
            name: name,
            date: date,
            status: status
        };

        const response = await fetch("/todos/create", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(body)
        });

        if (response.ok) {
            alert("Todo added!");
            location.reload();
        } else {
            alert("Error adding todo");
        }
    }

    async function saveRow(id) {
        const name = document.getElementById(`name-${id}`).innerText;
        const date = document.getElementById(`date-${id}`).innerText;
        const status = document.getElementById(`status-${id}`).innerText;

        const body = {
            name: name,
            date: date,
            status: status
        };

        const response = await fetch(`/todos/update/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(body)
        });

        if (response.ok) {
            alert("Saved!");
        } else {
            alert("Error saving data");
        }
    }
    </script>
    """

    return html

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

# Include routers
app.include_router(todo.router)