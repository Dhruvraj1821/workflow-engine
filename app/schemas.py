import uuid
from datetime import datetime
from typing import Annotated, Literal, Union

from pydantic import BaseModel, Field, model_validator

from app.models import RunStatus

from app.graph import CycleError, UnknownDependencyError, topological_order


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

    @model_validator(mode="after")
    def validate_dag(self) -> "WorkflowCreate":
        graph = {step.name: step.depends_on for step in self.steps}
        try: 
            topological_order(graph)
        except UnknownDependencyError as exc:
            raise ValueError(str(exc)) from exc
        except CycleError as exc:
            raise ValueError(str(exc)) from exc
        return self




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