import uuid
from datetime import datetime
from typing import Annotated, Literal, Union

from pydantic import BaseModel, Field

from app.models import RunStatus


class WebhookStep(BaseModel):
    type: Literal['webhook']
    name: str
    url: str
    depends_on: list[str] = []


class EmailStep(BaseModel):
    type: Literal['email']
    name: str
    to: str
    template: str
    depends_on: list[str] = []


class DelayStep(BaseModel):
    type: Literal['delay']
    name: str
    seconds: int
    depends_on: list[str] = []


StepDefinition = Annotated[
    Union[WebhookStep, EmailStep, DelayStep], Field(discriminator='type')
]


class WorkflowCreate(BaseModel):
    name: str
    owner_id: str
    steps: list[StepDefinition]


class WorkflowRead(BaseModel):
    id: uuid.UUID
    name: str
    owner_id: str
    definition: dict
    created_at: datetime

    model_config = {'from_attributes': True}


class WorkflowRunRead(BaseModel):
    id: uuid.UUID
    workflow_id: uuid.UUID
    status: RunStatus
    started_at: datetime | None
    finished_at: datetime | None

    model_config = {'from_attributes': True}