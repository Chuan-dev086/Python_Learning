import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
FILE_NAME = "todos.json"


# ==========================================
# 数据模型 (Pydantic)
# ==========================================
# 接收前端传来的数据（只需要任务名字）
class TaskItem(BaseModel):
    task: str


# 接收前端传来的更新数据（只需要完成状态）
class TaskUpdate(BaseModel):
    is_done: bool


# ==========================================
# 辅助函数
# ==========================================
def load_todos():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_todos(todo_list):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(todo_list, file, indent=4, ensure_ascii=False)


# ==========================================
# API 接口
# ==========================================


# 1. 获取所有任务
@app.get("/todos")
def get_todos():
    return {"todos": load_todos()}


# 2. 添加新任务 (注意这里生成 id 的逻辑)
@app.post("/todos")
def add_todo(item: TaskItem):
    current_todos = load_todos()

    # 生成新任务的 ID：如果列表为空从 1 开始，否则在最大 ID 的基础上 +1
    new_id = 1
    if len(current_todos) > 0:
        # 找出当前列表里最大的 id，然后加 1
        new_id = max(todo["id"] for todo in current_todos) + 1

    # 构建新的字典对象
    new_task = {"id": new_id, "task": item.task, "is_done": False}  # 默认未完成

    current_todos.append(new_task)
    save_todos(current_todos)
    return {"message": "Task added", "new_task": new_task}


# 3. 标记任务完成/未完成 (PATCH 请求用于部分更新)
@app.patch("/todos/{task_id}")
def update_todo_status(task_id: int, update_data: TaskUpdate):
    current_todos = load_todos()

    for todo in current_todos:
        if todo["id"] == task_id:
            todo["is_done"] = update_data.is_done
            save_todos(current_todos)
            return {"message": "Task updated", "task": todo}

    # 如果循环完了都没找到这个 id
    raise HTTPException(status_code=404, detail="Task not found")


# 4. 根据 ID 删除任务
@app.delete("/todos/{task_id}")
def delete_todo(task_id: int):
    current_todos = load_todos()

    # 找出 id 匹配的那个任务
    for todo in current_todos:
        if todo["id"] == task_id:
            current_todos.remove(todo)
            save_todos(current_todos)
            return {"message": f"Task {task_id} deleted"}

    raise HTTPException(status_code=404, detail="Task not found")
