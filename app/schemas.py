from pydantic import BaseModel
from typing import Optional

class VacancyCreate(BaseModel):
    company: str
    title: str
    link: Optional[str] = None

class VacancyOut(BaseModel):
    id: int
    company: str
    link: Optional[str]
    status: str

    class Config:
        from_attributes = True

class StatusUpdate(BaseModel):
    status: str
    