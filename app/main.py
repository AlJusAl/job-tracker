from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .db import engine, SessionLocal, Base
from .models import Vacancy
from .schemas import VacancyCreate, VacancyOut, StatusUpdate

from typing import List


app = FastAPI(title="Job Tracker")

@app.on_event("startup")
def on_startup():

    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/vacancies",
response_model=VacancyOut)
def create_vacancy(
    data: VacancyCreate,
    db: Session = Depends(get_db),
):
    vacancy = Vacancy(
        company=data.company,
        title=data.title,
        link=data.link,
        status="new"
    )
    db.add(vacancy)
    db.commit()
    db.refresh(vacancy)

    return vacancy

@app.get("/vacancies", response_model=list[VacancyOut])
def list_vacancies(db: Session = Depends(get_db)):
    return db.query(Vacancy).order_by(Vacancy.id.desc()).all()


@app.patch("/vacancies/{vacancy_id}", response_model=VacancyOut)
def update_status(vacancy_id: int, data: StatusUpdate, db: Session = Depends(get_db)):
    v = db.query(Vacancy).filter(Vacancy.id == vacancy_id).first()
    if v is None:
        raise HTTPException(status_code=404, detail="Vacancy not found")

    v.status = data.status
    db.commit()
    db.refresh(v)
    return v