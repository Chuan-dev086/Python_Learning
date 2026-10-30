import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# Create a FastAPI application instance.
app = FastAPI()

# Configure CORS to allow requests from any origin.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    allow_headers=["*"],  # Allow all headers
)

# Set the name of the JSON file used to store tasks.
FILE_NAME = "todos.json"


# ==========================================
# Data Models (Pydantic)
# ==========================================


# Define the request body for creating a task.
class TaskItem(BaseModel):
    task: str


# Define the request body for updating a task's completion status.
class TaskUpdate(BaseModel):
    is_done: bool


# ==========================================
# Helper Functions
# ==========================================


# Load the task list from the JSON file.
def load_todos():
    try:
        # Open the file in read mode with UTF-8 encoding.
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            # Convert the JSON data into Python objects.
            return json.load(file)
    except FileNotFoundError:
        # Return an empty list if the file does not exist.
        return []


# Save the task list to the JSON file.
def save_todos(todo_list):
    # Create the file if it does not exist, or overwrite it if it does.
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        # Write the list as formatted JSON and preserve non-ASCII characters.
        json.dump(todo_list, file, indent=4, ensure_ascii=False)


# ==========================================
# API Endpoints
# ==========================================


# 1. Retrieve all tasks.
@app.get("/todos")
def get_todos():
    # Load and return the task list.
    return {"todos": load_todos()}


# 2. Add a new task.
@app.post("/todos")
def add_todo(item: TaskItem):
    # Load the existing tasks.
    current_todos = load_todos()

    # Use 1 as the ID if the task list is empty.
    new_id = 1

    if len(current_todos) > 0:
        # Find the highest existing task ID and add 1.
        new_id = max(todo["id"] for todo in current_todos) + 1

    # Create a task dictionary with an ID, a name, and a completion status.
    # New tasks are marked as incomplete by default.
    new_task = {"id": new_id, "task": item.task, "is_done": False}

    # Add the new task to the list.
    current_todos.append(new_task)

    # Save the updated list.
    save_todos(current_todos)

    # Return a success message and the newly created task.
    return {"message": "Task added", "new_task": new_task}


# 3. Update a task's completion status.
@app.patch("/todos/{task_id}")
def update_todo_status(task_id: int, update_data: TaskUpdate):
    # Load the existing tasks.
    current_todos = load_todos()

    # Search for a task with the requested ID.
    for todo in current_todos:
        if todo["id"] == task_id:
            # Update the task's completion status.
            todo["is_done"] = update_data.is_done

            # Save the updated list.
            save_todos(current_todos)

            # Return a success message and the updated task.
            return {"message": "Task updated", "task": todo}

    # Return a 404 error if no matching task is found.
    raise HTTPException(status_code=404, detail="Task not found")


# 4. Delete a task by its ID.
@app.delete("/todos/{task_id}")
def delete_todo(task_id: int):
    # Load the existing tasks.
    current_todos = load_todos()

    # Search for a task with the requested ID.
    for todo in current_todos:
        if todo["id"] == task_id:
            # Remove the matching task from the list.
            current_todos.remove(todo)

            # Save the updated list.
            save_todos(current_todos)

            # Return a success message.
            return {"message": f"Task {task_id} deleted"}

    # Return a 404 error if no matching task is found.
    raise HTTPException(status_code=404, detail="Task not found")
