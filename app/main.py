from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.routers import contacts


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Contacts API",
    description=(
        "REST API для зберігання та управління контактами. "
        "Підтримує CRUD, пошук та дні народження на найближчі 7 днів."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(contacts.router)


@app.get("/", tags=["root"])
def root():
    return {
        "message": "Contacts API",
        "docs": "/docs",
        "redoc": "/redoc",
    }
