"""
This module defines the main project endpoints
"""

from fastapi import APIRouter
from src.auth.router import router as auth_router
from src.payment.router import router as payment_router

router = APIRouter(prefix="/v1", tags=["v1"])

router.include_router(auth_router)
router.include_router(payment_router)
