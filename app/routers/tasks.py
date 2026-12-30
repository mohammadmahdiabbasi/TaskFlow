
from fastapi import APIRouter, HTTPException, Depends, status, Query
from sqlalchemy import asc, desc
from sqlalchemy.orm import Session

from app.schemas import TaskCreate, TaskResponse, TaskUpdate
from app.models import Task
from app.db_dependencies import get_db
from app.dependencies import get_current_user


router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


# Create task
@router.post(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(
    task: TaskCreate,
    current_user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_task = Task(
        title=task.title,
        description=task.description,
        status=task.status.value,
        user_id=current_user_id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# Get tasks by user ID
@router.get("/user/{user_id}", response_model=list[TaskResponse])
def get_tasks_by_user(
    user_id: int,
    current_user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user_id != current_user_id:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    return db.query(Task).filter(
        Task.user_id == current_user_id
    ).all()


# Get current user's tasks with pagination
@router.get("/", response_model=list[TaskResponse])
def get_all_tasks(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    search: str | None = Query(default=None, min_length=1, max_length=100),
    sort_by: str = Query(default="id", pattern="^(id|title|status)$"),
    order: str = Query(default="asc", pattern="^(asc|desc)$"),
    current_user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    sort_column = {
        "id": Task.id,
        "title": Task.title,
        "status": Task.status
    }[sort_by]

    sort_direction = asc if order == "asc" else desc

    query = db.query(Task).filter(
        Task.user_id == current_user_id
    )

    if search:
        query = query.filter(
            Task.title.ilike(f"%{search}%")
        )

    return query.order_by(
        sort_direction(sort_column)
    ).offset(skip).limit(limit).all()


# Get task by ID
@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    current_user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# Update task
@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    current_user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    update_data = task_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        if key == "status":
            value = value.value

        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task


# Delete task
@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_task(
    task_id: int,
    current_user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user_id
    ).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return
