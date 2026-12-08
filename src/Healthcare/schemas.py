import uuid
from datetime import datetime

from pydantic import BaseModel


class Patient(BaseModel):
    patient_id: int
    uid: uuid.UUID
    age: int
    gender: str
    symptoms: str
    symptoms_cout: int
    disease: str
    date_created: datetime
    date_updated: datetime


class CreatePatient(BaseModel):
    patient_id: int
    uid: uuid.UUID
    age: int
    gender: str
    symptoms: str
    symptoms_cout: int
    disease: str


class UpdatePatient(BaseModel):
    age: int
    symptoms: str
    symptoms_count: int
    disease: str
