from pydantic import BaseModel
from typing import Literal, Union


class DataAccessTaskCreate(BaseModel):
    type: Literal["data_access"]
    dataset: str
    reason: str


class ResourceProvisionTaskCreate(BaseModel):
    type: Literal["resource_provision"]
    resource_type: str
    quantity: int


class ConfigChangeTaskCreate(BaseModel):
    type: Literal["config_change"]
    config_key: str
    new_value: str


TaskCreateUnion = Union[
    DataAccessTaskCreate,
    ResourceProvisionTaskCreate,
    ConfigChangeTaskCreate
]