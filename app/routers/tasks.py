from fastapi import APIRouter
from uuid import UUID

from schemas.task_schema import TaskCreateUnion
from controllers.task_controllers import (
    create_task,
    get_task,
    approve_task,
    reject_task
)

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/")
async def create(task: TaskCreateUnion):
    return await create_task(task)


@router.get("/{task_id}")
async def read(task_id: UUID):
    return await get_task(task_id)


@router.patch("/{task_id}/approve")
async def approve(task_id: UUID):
    return await approve_task(task_id)


@router.patch("/{task_id}/reject")
async def reject(task_id: UUID):
    return await reject_task(task_id)