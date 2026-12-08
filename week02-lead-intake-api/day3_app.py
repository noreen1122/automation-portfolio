from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Leads – Day 3")


class LeadIn(BaseModel):
    name: str = Field(min_length=2)
    phone: str
    city: str = "Lahore"
    budget_pkr: int | None = Field(default=None, ge=0)


class Lead(LeadIn):
    id: int


leads: dict[int, Lead] = {}  # in-memory "database" (restart par data gayab)


@app.get("/")
def home():
    return {"message": "Assalam o Alaikum! Lead API is running"}


@app.post("/leads", status_code=201)
def create_lead(lead_in: LeadIn) -> Lead:
    lead = Lead(id=len(leads) + 1, **lead_in.model_dump())
    leads[lead.id] = lead
    return lead


@app.get("/leads")
def list_leads(city: str | None = None) -> list[Lead]:
    return [l for l in leads.values() if city is None or l.city == city]


@app.get("/leads/{lead_id}")
def get_lead(lead_id: int) -> Lead:
    if lead_id not in leads:
        raise HTTPException(status_code=404, detail="Lead not found")
    return leads[lead_id]


@app.delete("/leads/{lead_id}", status_code=204)
def delete_lead(lead_id: int):
    if leads.pop(lead_id, None) is None:
        raise HTTPException(status_code=404, detail="Lead not found")
class LeadUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2)
    city: str | None = None
    budget_pkr: int | None = Field(default=None, ge=0)
@app.patch("/leads/{lead_id}")
def update_lead(lead_id: int, patch: LeadUpdate) -> Lead:
    if lead_id not in leads:
        raise HTTPException(status_code=404, detail="Lead not found")
    existing = leads[lead_id]
    updates = patch.model_dump(exclude_unset=True)
    updated = existing.model_copy(update=updates)
    leads[lead_id] = updated
    return updated
