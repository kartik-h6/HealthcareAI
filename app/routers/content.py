"""Read-only content endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db import get_db
from app.models import Condition
from app.schemas import ConditionSummary

router = APIRouter(tags=["content"])


@router.get("/api/conditions", response_model=list[ConditionSummary])
def list_conditions(db: Session = Depends(get_db)) -> list[ConditionSummary]:
    rows = db.execute(
        select(Condition).options(selectinload(Condition.content)).order_by(Condition.name)
    ).scalars().all()
    return [
        ConditionSummary(
            slug=c.slug,
            name=c.name,
            body_system=c.body_system,
            status=c.status,
            content_blocks=len(c.content),
        )
        for c in rows
    ]


@router.get("/api/conditions/{slug}", response_model=ConditionSummary)
def get_condition(slug: str, db: Session = Depends(get_db)) -> ConditionSummary:
    condition = db.execute(
        select(Condition).where(Condition.slug == slug).options(selectinload(Condition.content))
    ).scalar_one_or_none()
    if condition is None:
        raise HTTPException(status_code=404, detail="condition not found")
    return ConditionSummary(
        slug=condition.slug,
        name=condition.name,
        body_system=condition.body_system,
        status=condition.status,
        content_blocks=len(condition.content),
    )
