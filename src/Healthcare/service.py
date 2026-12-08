from sqlmodel import asc, select
from sqlmodel.ext.asyncio.session import AsyncSession

from .models import Patient
from .schemas import CreatePatient, UpdatePatient


class PatientService:
    async def get_all_patients(self, session: AsyncSession):
        statement = select(Patient).order_by(asc(Patient.date_created))
        result = await session.exec(statement)
        return result.all()

    async def get_patient(self, pt_uid: int, session: AsyncSession):
        statement = select(Patient).where(Patient.uid == pt_uid)
        result = await session.exec(statement)
        patient = result.first()
        return patient if patient is not None else None

    async def create_patient(self, pt_data: CreatePatient, session: AsyncSession):
        patient_data_dict = pt_data.model_dump()
        new_patient = Patient(**patient_data_dict)
        session.add(new_patient)
        await session.commit()
        return new_patient

    async def update_patient(
        self, pt_uid: int, update_pt: UpdatePatient, session: AsyncSession
    ):
        update_patient = self.get_patient(pt_uid, session)
        if update_patient is not None:
            update_data_dict = update_pt.model_dump()
            for k, v in update_data_dict.items():
                setattr(update_patient, k, v)
            await session.commit()
            return update_patient
        else:
            return None

    async def delete_patient(self, pt_uid: int, session: AsyncSession):
        delete_patient = self.get_patient(pt_uid, session)
        if delete_patient is not None:
            await session.delete(delete_patient)
            await session.commit()
        else:
            return None
