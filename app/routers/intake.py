"""Triage endpoint.

POST /api/triage is the whole product surface in v1.0. The server-rendered
form arrives in Phase 4 and will call the same build_response() path, so there
is exactly one place where the safety boundaries are enforced.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas import IntakeRequest, TriageResponse
from app.services.content import build_response

router = APIRouter(tags=["triage"])


@router.post("/api/triage", response_model=TriageResponse)
def triage(payload: IntakeRequest, db: Session = Depends(get_db)) -> TriageResponse:
    return build_response(db, payload.symptoms, payload.age_band, payload.duration)
