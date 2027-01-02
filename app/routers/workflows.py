from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Workflow
from app.schemas import WorkflowCreate, WorkflowRead

router = APIRouter(prefix='/workflows', tags=['workflows'])


@router.post('', response_model=WorkflowRead, status_code=201)
def create_workflow(payload: WorkflowCreate, db: Session = Depends(get_db)) -> Workflow:
    workflow = Workflow(
        name=payload.name,
        owner_id=payload.owner_id,
        definition={'steps': [s.model_dump() for s in payload.steps]},
    )
    db.add(workflow)
    db.commit()
    db.refresh(workflow)
    return workflow


@router.get('/{workflow_id}', response_model=WorkflowRead)
def get_workflow(workflow_id: UUID, db: Session = Depends(get_db)) -> Workflow:
    workflow = db.get(Workflow, workflow_id)
    if workflow is None:
        raise HTTPException(status_code=404, detail='Workflow not found')
    return workflow