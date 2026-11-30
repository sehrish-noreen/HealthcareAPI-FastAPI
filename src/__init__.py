from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.Healthcare.routes import api_router


@asynccontextmanager
async def life_span(app: FastAPI):
    # start and shut down server safely
    print(f"server starting!")
    yield
    print("server stopped!")


version = "v1"
app = FastAPI(
    version=version,
    title="HealtcareAPI",
    description="Health services RestAPI - Patient Data Management",
    lifespan=life_span,
)
app.include_router(api_router, prefix=f"/hcapi/{version}", tags=["hcapi"])
