"""
Admin panel endpoints
"""

from fastapi import APIRouter, Header, HTTPException
from typing import Optional
from pydantic import BaseModel
from utils.config import get_settings

router = APIRouter()

class ConfigInfo(BaseModel):
    """Configuration info response"""
    alipay_app_id: str
    ghealth_api_base: str
    features: dict

@router.get("/config", response_model=ConfigInfo)
async def get_config(admin_key: Optional[str] = Header(None)):
    """Get configuration info (admin only)"""
    settings = get_settings()
    
    # Verify admin key
    if admin_key != settings.ADMIN_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    return ConfigInfo(
        alipay_app_id=settings.ALIPAY_APP_ID,
        ghealth_api_base=settings.GHEALTH_API_BASE,
        features={
            "health_report": "/api/health-report",
            "diet_plan": "/api/diet-plan",
            "japan_medical": "/api/japan-medical",
            "subhealth_test": "/api/subhealth-test",
            "medical_beauty": "/api/medical-beauty",
            "sleep_assessment": "/api/sleep-assessment",
            "women_health": "/api/women-health",
            "tcm_constitution": "/api/tcm-constitution",
            "vaccine_consult": "/api/vaccine-consult",
            "anti_aging": "/api/anti-aging"
        }
    )

@router.get("/status")
async def admin_status(admin_key: Optional[str] = Header(None)):
    """Admin status endpoint"""
    settings = get_settings()
    
    if admin_key != settings.ADMIN_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    return {
        "status": "operational",
        "app_id": settings.ALIPAY_APP_ID,
        "api_base": settings.GHEALTH_API_BASE
    }
