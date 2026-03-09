from enum import Enum
from pydantic import BaseModel, Field
from typing import Union, Annotated, Literal
from uuid import UUID, uuid4


class TaskStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class BaseTask(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    status: TaskStatus = TaskStatus.PENDING


class DataAccessTask(BaseTask):
    type: Literal["data_access"]
    dataset: str
    reason: str


class ResourceProvisionTask(BaseTask):
    type: Literal["resource_provision"]
    resource_type: str
    quantity: int


class ConfigChangeTask(BaseTask):
    type: Literal["config_change"]
    config_key: str
    new_value: str


TaskUnion = Annotated[
    Union[
        DataAccessTask,
        ResourceProvisionTask,
        ConfigChangeTask
    ],
    Field(discriminator="type")
]