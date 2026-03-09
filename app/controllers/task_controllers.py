from uuid import UUID
from fastapi import HTTPException
from repositories.task_repository import task_repository
from models.task_models import (
    DataAccessTask,
    ResourceProvisionTask,
    ConfigChangeTask,
    TaskStatus
)


async def create_task(task_data):

    if task_data.type == "data_access":
        task = DataAccessTask(**task_data.model_dump())

    elif task_data.type == "resource_provision":
        task = ResourceProvisionTask(**task_data.model_dump())

    elif task_data.type == "config_change":
        task = ConfigChangeTask(**task_data.model_dump())

    else:
        raise HTTPException(status_code=400, detail="Invalid task type")

    return await task_repository.create_task(task)


async def get_task(task_id: UUID):

    task = await task_repository.get_task(task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


async def approve_task(task_id: UUID):

    task = await get_task(task_id)

    if task.status != TaskStatus.PENDING:
        raise HTTPException(status_code=400, detail="Invalid status transition")

    task.status = TaskStatus.APPROVED
    return await task_repository.update_task(task)


async def reject_task(task_id: UUID):

    task = await get_task(task_id)

    if task.status != TaskStatus.PENDING:
        raise HTTPException(status_code=400, detail="Invalid status transition")

    task.status = TaskStatus.REJECTED
    return await task_repository.update_task(task)