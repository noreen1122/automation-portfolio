"""Lead Intake API – Week 2 project (Day 4)."""
import logging
from contextlib import asynccontextmanager
from typing import Optional

from dotenv import load_dotenv

load_dotenv()  # before importing modules that read env vars

from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlmodel import Session, select

from database import create_db, get_session
from models import Lead, LeadCreate, LeadStatus, LeadUpdate
from security import require_api_key

logging.basicConfig(
    level="INFO", format="%(asctime)s %(levelname)s %(name)s: %(message)s"
)
log = logging.getLogger("lead_api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield


app = FastAPI(title="Lead Intake API", version="1.0", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/leads", status_code=201, dependencies=[Depends(require_api_key)])
def create_lead(
    lead_in: LeadCreate, session: Session = Depends(get_session)
) -> Lead:
    if session.exec(select(Lead).where(Lead.phone == lead_in.phone)).first():
        raise HTTPException(
            status.HTTP_409_CONFLICT,
            f"A lead with phone {lead_in.phone} already exists",
        )
    lead = Lead.model_validate(lead_in)
    session.add(lead)
    session.commit()
    session.refresh(lead)
    return lead


@app.get("/leads", dependencies=[Depends(require_api_key)])
def list_leads(
    city: Optional[str] = None,
    status_: Optional[LeadStatus] = Query(default=None, alias="status"),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    session: Session = Depends(get_session),
) -> list[Lead]:
    query = select(Lead)
    if city is not None:
        query = query.where(Lead.city == city)
    if status_ is not None:
        query = query.where(Lead.status == status_)
    query = query.order_by(Lead.id).offset(offset).limit(limit)
    return list(session.exec(query).all())


@app.get("/leads/{lead_id}", dependencies=[Depends(require_api_key)])
def get_lead(lead_id: int, session: Session = Depends(get_session)) -> Lead:
    lead = session.get(Lead, lead_id)
    if not lead:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Lead not found")
    return lead


@app.patch("/leads/{lead_id}", dependencies=[Depends(require_api_key)])
def update_lead(
    lead_id: int,
    changes: LeadUpdate,
    session: Session = Depends(get_session),
) -> Lead:
    lead = get_lead(lead_id=lead_id, session=session)
    updates = changes.model_dump(exclude_unset=True)
    lead.sqlmodel_update(updates)
    session.add(lead)
    session.commit()
    session.refresh(lead)
    return lead
