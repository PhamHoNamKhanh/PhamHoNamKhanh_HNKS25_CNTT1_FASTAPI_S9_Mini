from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

app = FastAPI()

tasks_db = [
    {
        "id": 1,
        "title": "Thiết kế database Shop AI",
        "description": "Xây dựng bảng và tối ưu index",
        "assignee": "QuyDev",
        "priority": 1,
        "status": "todo",
        "created_at": "2026-07-01T09:00:00Z"
    },
    {
        "id": 2,
        "title": "Code bộ API Authen",
        "description": "Triển khai filter verify JWT token",
        "assignee": "FixerQ",
        "priority": 2,
        "status": "done",
        "created_at": "2026-07-01T10:00:00Z"
    }
]

class NewTaskCreate(BaseModel):
    title: str
    description: str
    assignee: str
    priority: int

class UpdateStatus(BaseModel):
    status: str

class Blanktasks(BaseModel):
    title: str
    description: str
    assignee: str
    priority: int
@app.get("/tasks")
def get_all_tasks(status: Optional[str] = None):
    if status is None or status =="":
        return Blanktasks
    if status:
        return [item for item in tasks_db if item["status"] == status]
    return tasks_db 

@app.post("/tasks")
def create_task(task: NewTaskCreate):
    for item in tasks_db:
        if item["title"] == task.title:
            raise HTTPException(status_code=400, detail="Tiêu đề đã tồn tại!")

    new_task = {
        "id": len(tasks_db) + 1,
        "title": task.title,
        "description": task.description,
        "assignee": task.assignee,
        "priority": task.priority,
        "status": "todo",
        "created_at": datetime.now()
    }
    tasks_db.append(new_task)
    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, status_update: UpdateStatus):
    for item in tasks_db:
        if item["id"] == task_id:
            if item["status"] == "done":
                raise HTTPException(status_code=400, detail="Không thể cập nhật lùi trạng thái!")
            item["status"] = status_update.status
            return item
    raise HTTPException(status_code=404, detail="Không tìm thấy task!")
