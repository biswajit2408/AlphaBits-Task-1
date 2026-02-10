from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api import deps
from app.models.todo import Todo
from app.models.user import User
from app.schemas.todo import TodoCreate, TodoUpdate, Todo as TodoSchema

router = APIRouter()

@router.post("/", response_model=TodoSchema)
async def create_todo(
    *,
    db: AsyncSession = Depends(deps.get_db),
    todo_in: TodoCreate,
    current_user: User = Depends(deps.get_current_user),
):
    """Create new todo."""
    todo = Todo(
        title=todo_in.title,
        description=todo_in.description,
        status=todo_in.status,
        owner_id=current_user.id,
    )
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return todo

@router.get("/", response_model=List[TodoSchema])
async def read_todos(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    status: str = None,
    current_user: User = Depends(deps.get_current_user),
):
    """Retrieve todos with optional filtering."""
    query = select(Todo).where(Todo.owner_id == current_user.id)
    
    if status:
        query = query.where(Todo.status == status)
        
    result = await db.execute(query.offset(skip).limit(limit))
    todos = result.scalars().all()
    return todos

@router.get("/{id}", response_model=TodoSchema)
async def read_todo_by_id(
    id: int,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
):
    """Get a specific todo by id."""
    result = await db.execute(
        select(Todo).where(Todo.id == id, Todo.owner_id == current_user.id)
    )
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@router.put("/{id}", response_model=TodoSchema)
async def update_todo(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    todo_in: TodoUpdate,
    current_user: User = Depends(deps.get_current_user),
):
    """Update a todo."""
    result = await db.execute(
        select(Todo).where(Todo.id == id, Todo.owner_id == current_user.id)
    )
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    update_data = todo_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(todo, field, value)
    
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return todo

@router.delete("/{id}", response_model=TodoSchema)
async def delete_todo(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
):
    """Delete a todo."""
    result = await db.execute(
        select(Todo).where(Todo.id == id, Todo.owner_id == current_user.id)
    )
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    await db.delete(todo)
    await db.commit()
    return todo
