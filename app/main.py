from fastapi import FastAPI
from app.api.router import api_router
from app.core.config import settings
from app.core.logging import setup_logging
from app.db.session import engine
from app.db.base import Base

setup_logging()

app = FastAPI(title=settings.app_name)

app.include_router(api_router, prefix=settings.api_prefix)

Base.metadata.create_all(bind=engine)
