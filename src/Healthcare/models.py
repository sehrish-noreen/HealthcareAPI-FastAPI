import uuid
from datetime import datetime

import sqlalchemy.dialects.postgresql as pg
from sqlmodel import Column, Field, SQLModel


class Patient(SQLModel, table=True):
    __tablename__ = "Patients"
    uid: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID, nullable=False, primary_key=True, default=uuid.uuid4()
        )
    )
    patient_id: int
    age: int
    gender: str
    symptoms: str
    symptoms_cout: int
    disease: str
    date_created: datetime = Field(Column(pg.TIMESTAMP, default=datetime.now))
    date_updated: datetime = Field(Column(pg.TIMESTAMP, default=datetime.now))

    def __repr__(self):
        return f"<Patient {self.patient_id}>"
