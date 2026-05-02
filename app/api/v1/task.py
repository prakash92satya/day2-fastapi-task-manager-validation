from fastapi import APIRouter, HTTPException
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse

router = APIRouter()

tasks = []
task_id = 1


@router.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
    return tasks


@router.post("/tasks", response_model=TaskResponse)
def create_task(task: TaskCreate):
    global task_id

    new_task = {
        "id": task_id,
        "title": task.title,
        "description": task.description,
        "deadline": task.deadline,
        "completed": False,
    }

    tasks.append(new_task)
    task_id += 1

    return new_task


@router.put("/tasks/{id}", response_model=TaskResponse)
def update_task(id: int, task: TaskUpdate):
    for t in tasks:
        if t["id"] == id:

            if task.title is not None:
                t["title"] = task.title
            if task.description is not None:
                t["description"] = task.description
            if task.deadline is not None:
                t["deadline"] = task.deadline
            if task.completed is not None:
                t["completed"] = task.completed

            return t

    raise HTTPException(status_code=404, detail="Task not found")