"""
Global Health Alipay API Gateway
Main application entry point
"""

import os
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from routers import alipay, health, admin
from utils.config import settings
from utils.logger import logger

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    logger.info("Starting Global Health Alipay API Gateway")
    logger.info(f"Alipay App ID: {settings.ALIPAY_APP_ID}")
    logger.info(f"Global Health API Base: {settings.GHEALTH_API_BASE}")
    yield
    logger.info("Shutting down Global Health Alipay API Gateway")

app = FastAPI(
    title="Global Health Alipay API Gateway",
    description="API Gateway for integrating Alipay AI Collect with ghealthorg.com",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["Health"])
app.include_router(alipay.router, prefix="/api", tags=["Alipay"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions"""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail}
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle general exceptions"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error"}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=os.getenv("ENV") == "development"
    )
