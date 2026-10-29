from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

todo_list = []


class TaskItem(BaseModel):
    task: str


@app.get("/todos")
def get_todos():
    return {"todos": todo_list}


@app.post("/todos")
def add_todo(item: TaskItem):
    todo_list.append(item.task)
    return {"message": "Task added successfully", "current_list": todo_list}


@app.delete("/todos/{task_name}")
def delete_todo(task_name: str):
    if task_name in todo_list:
        todo_list.remove(task_name)
        return {"message": f"Task '{task_name}' deleted"}
    else:
        raise HTTPException(status_code=404, detail="Task Not Found")
