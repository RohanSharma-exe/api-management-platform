from fastapi import APIRouter
from app.api.health import router as health_router
from app.api.admin import router as admin_router
from app.api.example import router as example_router
from app.api.v1.payments import router as payments_v1_router

api_router = APIRouter()
api_router.include_router(health_router, tags=["health"])
api_router.include_router(admin_router)
api_router.include_router(example_router)
api_router.include_router(payments_v1_router)
