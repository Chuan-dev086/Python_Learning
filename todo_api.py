import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create a FastAPI application instance.
app = FastAPI()

# Set the name of the JSON file used to store tasks.
FILE_NAME = "todos.json"


# Load the task list from the JSON file.
def load_todos():
    try:
        # Open the file in read mode with UTF-8 encoding.
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            # Convert the JSON data into a Python list.
            return json.load(file)
    except FileNotFoundError:
        # Return an empty list if the file does not exist.
        return []


# Save the task list to the JSON file.
def save_todos(todo_list):
    # Open the file in write mode.
    # Create the file if it does not exist, or overwrite it if it does.
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        # Convert the Python list into JSON and write it to the file.
        # Keep non-ASCII characters readable and use four-space indentation.
        json.dump(todo_list, file, ensure_ascii=False, indent=4)


# Define the expected structure of the request body for adding a task.
class TaskItem(BaseModel):
    task: str


# Handle GET requests to retrieve all tasks.
@app.get("/todos")
def get_todos():
    # Load the existing tasks from the file.
    current_todos = load_todos()

    # Return the tasks in a JSON response.
    return {"todos": current_todos}


# Handle POST requests to add a new task.
@app.post("/todos")
def add_todo(item: TaskItem):
    # Load the existing tasks.
    current_todos = load_todos()

    # Add the task from the request body to the list.
    current_todos.append(item.task)

    # Save the updated list to the file.
    save_todos(current_todos)

    # Return a success message and the updated task list.
    return {"message": "Task added successfully", "current_list": current_todos}


# Handle DELETE requests to remove a task by its name.
@app.delete("/todos/{task_name}")
def delete_todo(task_name: str):
    # Load the existing tasks.
    current_todos = load_todos()

    # Check whether the requested task exists.
    if task_name in current_todos:
        # Remove the first matching task from the list.
        current_todos.remove(task_name)

        # Save the updated list to the file.
        save_todos(current_todos)

        # Return a success message.
        return {"message": f"Task '{task_name}' deleted"}
    else:
        # Return a 404 error if the task cannot be found.
        raise HTTPException(status_code=404, detail="Task Not Found")
