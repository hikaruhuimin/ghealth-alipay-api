"""
Configuration management
"""

import os
from pathlib import Path
from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings"""
    
    # Alipay configuration
    ALIPAY_APP_ID: str = "2021006151672743"
    ALIPAY_PRIVATE_KEY_PATH: str = "./支付宝AI收/app_private_key.pem"
    ALIPAY_PUBLIC_KEY_PATH: str = "./支付宝AI收/alipay_public_key.pem"
    
    # Global Health API
    GHEALTH_API_BASE: str = "https://ghealthorg.com"
    
    # Admin configuration
    ADMIN_KEY: str = "vitalcare2026"
    
    # Server configuration
    PORT: int = 8000
    ENV: str = "production"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
    
    def get_alipay_private_key(self) -> str:
        """Read Alipay private key"""
        key_path = Path(self.ALIPAY_PRIVATE_KEY_PATH)
        if not key_path.exists():
            raise FileNotFoundError(f"Alipay private key not found: {key_path}")
        return key_path.read_text(encoding="utf-8")
    
    def get_alipay_public_key(self) -> str:
        """Read Alipay public key"""
        key_path = Path(self.ALIPAY_PUBLIC_KEY_PATH)
        if not key_path.exists():
            raise FileNotFoundError(f"Alipay public key not found: {key_path}")
        return key_path.read_text(encoding="utf-8")

@lru_cache()
def get_settings() -> Settings:
    """Get cached settings"""
    return Settings()
