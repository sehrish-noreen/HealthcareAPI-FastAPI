from sqlmodel.ext.asyncio.session import AsyncSession

from .schemas import CreatePatient, UpdatePatient


class PatientService:
    async def all_patients(self, session: AsyncSession):
        pass

    async def patient(self, pt_id: int, session: AsyncSession):
        pass

    async def create_patient(self, pt_data: CreatePatient, session: AsyncSession):
        pass

    async def update_patient(
        self, pt_id: int, update_pt: UpdatePatient, session: AsyncSession
    ):
        pass

    async def delete_patient(self, pt_id: int, session: AsyncSession):
        pass
