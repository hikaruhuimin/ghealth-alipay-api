"""
Alipay API router - handles Alipay AI Collect requests
"""

import httpx
from fastapi import APIRouter, Request, HTTPException, Header
from fastapi.responses import JSONResponse
from typing import Optional, Dict, Any
from pydantic import BaseModel

from utils.config import get_settings
from utils.logger import logger
from .signature import verify_alipay_signature, sign_response

router = APIRouter()

class AlipayRequest(BaseModel):
    """Alipay AI Collect request format"""
    service: str
    action: str
    params: Dict[str, Any] = {}
    timestamp: Optional[str] = None
    sign: Optional[str] = None

class AlipayResponse(BaseModel):
    """Alipay AI Collect response format"""
    code: int
    message: str
    data: Optional[Dict[str, Any]] = None
    sign: Optional[str] = None

# API mapping configuration
API_MAPPINGS = {
    "health-report": {
        "endpoint": "/api/v1/lab-reports/interpret-text",
        "method": "POST",
        "transform_params": lambda p: {"text": p.get("report_text", "")}
    },
    "diet-plan": {
        "endpoint": "/api/v1/chat",
        "method": "POST",
        "prompt_template": "请为用户生成一份详细的饮食方案。用户信息：{user_info}。请考虑营养均衡、个性化需求等因素。",
        "transform_params": lambda p: {
            "message": {
                "role": "user",
                "content": p.get("prompt", "请生成一份健康的饮食方案")
            }
        }
    },
    "japan-medical": {
        "endpoint": "/api/v1/regenerative/treatments",
        "method": "GET",
        "transform_params": lambda p: {}
    },
    "subhealth-test": {
        "endpoint": "/api/v1/health/reports",
        "method": "GET",
        "transform_params": lambda p: {}
    },
    "medical-beauty": {
        "endpoint": "/api/v1/content",
        "method": "GET",
        "params": {"category": "medical-beauty"},
        "transform_params": lambda p: {"category": p.get("category", "medical-beauty")}
    },
    "sleep-assessment": {
        "endpoint": "/api/v1/chat",
        "method": "POST",
        "prompt_template": "请对用户的睡眠质量进行评估并给出改善建议。用户反馈：{user_feedback}。请提供专业的睡眠健康指导。",
        "transform_params": lambda p: {
            "message": {
                "role": "user",
                "content": p.get("feedback", "请评估我的睡眠质量")
            }
        }
    },
    "women-health": {
        "endpoint": "/api/v1/chat",
        "method": "POST",
        "prompt_template": "请为用户提供女性健康管理咨询。用户问题：{question}。请提供专业的健康建议。",
        "transform_params": lambda p: {
            "message": {
                "role": "user", 
                "content": p.get("question", "请提供女性健康建议")
            }
        }
    },
    "tcm-constitution": {
        "endpoint": "/api/v1/chat",
        "method": "POST",
        "prompt_template": "请对用户进行中医体质辨识。用户信息：{user_info}。请给出体质类型和建议。",
        "transform_params": lambda p: {
            "message": {
                "role": "user",
                "content": p.get("info", "请进行中医体质辨识")
            }
        }
    },
    "vaccine-consult": {
        "endpoint": "/api/v1/chat",
        "method": "POST",
        "prompt_template": "请为用户提供疫苗接种咨询服务。问题：{question}。请提供专业的疫苗建议。",
        "transform_params": lambda p: {
            "message": {
                "role": "user",
                "content": p.get("question", "请提供疫苗接种建议")
            }
        }
    },
    "anti-aging": {
        "endpoint": "/api/v1/regenerative/assess",
        "method": "POST",
        "transform_params": lambda p: {"user_data": p}
    }
}

async def forward_to_ghealth(service: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """Forward request to ghealthorg.com API"""
    settings = get_settings()
    
    if service not in API_MAPPINGS:
        raise HTTPException(status_code=404, detail=f"Service not found: {service}")
    
    mapping = API_MAPPINGS[service]
    endpoint = mapping["endpoint"]
    method = mapping["method"]
    transformed_params = mapping["transform_params"](params)
    
    url = f"{settings.GHEALTH_API_BASE}{endpoint}"
    
    logger.info(f"Forwarding {service} to {url}")
    logger.debug(f"Params: {transformed_params}")
    
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            if method == "GET":
                response = await client.get(url, params=transformed_params)
            else:
                response = await client.post(url, json=transformed_params)
            
            response.raise_for_status()
            result = response.json()
            
            logger.info(f"Successfully forwarded {service}")
            return result
            
        except httpx.TimeoutException:
            logger.error(f"Timeout forwarding {service}")
            raise HTTPException(status_code=504, detail="Gateway timeout")
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error forwarding {service}: {e}")
            raise HTTPException(status_code=e.response.status_code, detail=str(e))
        except Exception as e:
            logger.error(f"Error forwarding {service}: {e}", exc_info=True)
            raise HTTPException(status_code=500, detail=str(e))

@router.post("/health-report")
async def health_report(request: Request):
    """Lab report interpretation endpoint"""
    body = await request.json()
    result = await forward_to_ghealth("health-report", body)
    return result

@router.post("/diet-plan")
async def diet_plan(request: Request):
    """Diet plan generation endpoint"""
    body = await request.json()
    result = await forward_to_ghealth("diet-plan", body)
    return result

@router.get("/japan-medical")
async def japan_medical():
    """Japan medical tourism endpoint"""
    result = await forward_to_ghealth("japan-medical", {})
    return result

@router.get("/subhealth-test")
async def subhealth_test():
    """Sub-health assessment endpoint"""
    result = await forward_to_ghealth("subhealth-test", {})
    return result

@router.get("/medical-beauty")
async def medical_beauty():
    """Medical beauty info endpoint"""
    result = await forward_to_ghealth("medical-beauty", {})
    return result

@router.post("/sleep-assessment")
async def sleep_assessment(request: Request):
    """Sleep quality assessment endpoint"""
    body = await request.json()
    result = await forward_to_ghealth("sleep-assessment", body)
    return result

@router.post("/women-health")
async def women_health(request: Request):
    """Women's health consultation endpoint"""
    body = await request.json()
    result = await forward_to_ghealth("women-health", body)
    return result

@router.post("/tcm-constitution")
async def tcm_constitution(request: Request):
    """TCM constitution analysis endpoint"""
    body = await request.json()
    result = await forward_to_ghealth("tcm-constitution", body)
    return result

@router.post("/vaccine-consult")
async def vaccine_consult(request: Request):
    """Vaccine consultation endpoint"""
    body = await request.json()
    result = await forward_to_ghealth("vaccine-consult", body)
    return result

@router.post("/anti-aging")
async def anti_aging(request: Request):
    """Anti-aging assessment endpoint"""
    body = await request.json()
    result = await forward_to_ghealth("anti-aging", body)
    return result

# Unified Alipay callback endpoint
@router.post("/callback")
async def alipay_callback(request: Request):
    """
    Unified callback endpoint for Alipay AI Collect
    Accepts Alipay's callback format and routes to appropriate service
    """
    body = await request.json()
    
    service = body.get("service")
    action = body.get("action")
    params = body.get("params", {})
    
    logger.info(f"Alipay callback: service={service}, action={action}")
    
    if not service:
        raise HTTPException(status_code=400, detail="Missing service parameter")
    
    result = await forward_to_ghealth(service, params)
    
    # Sign response if needed
    response_data = {
        "code": 200,
        "message": "success",
        "data": result
    }
    
    return JSONResponse(content=response_data)
