from fastapi import APIRouter

from app.api.v1 import (
    health,
    plan
    
)

router = APIRouter()
router.include_router(health.router, prefix="/health", tags=["health"])
router.include_router(plan.router, prefix="/travel-planner", tags=["travel-planner"])