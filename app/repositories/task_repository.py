from typing import Dict
from uuid import UUID
from models.task_models import BaseTask

class TaskRepository:

    def __init__(self):
        self.tasks: Dict[UUID, BaseTask] = {}

    async def create_task(self, task: BaseTask):
        self.tasks[task.id] = task
        return task

    async def get_task(self, task_id: UUID):
        return self.tasks.get(task_id)

    async def update_task(self, task: BaseTask):
        self.tasks[task.id] = task
        return task


task_repository = TaskRepository()