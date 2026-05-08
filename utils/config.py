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
    
    # Key file paths (for local dev)
    ALIPAY_PRIVATE_KEY_PATH: str = "./keys/app_private_key.pem"
    ALIPAY_PUBLIC_KEY_PATH: str = "./keys/alipay_public_key.pem"
    
    # Key content (for production - env vars take priority)
    ALIPAY_PRIVATE_KEY: str = ""
    ALIPAY_PUBLIC_KEY: str = ""
    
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
        """Read Alipay private key - env var takes priority over file"""
        # Priority 1: Environment variable
        if self.ALIPAY_PRIVATE_KEY:
            key = self.ALIPAY_PRIVATE_KEY
            # Add PEM headers if missing
            if not key.startswith("-----"):
                key = f"-----BEGIN RSA PRIVATE KEY-----\n{key}\n-----END RSA PRIVATE KEY-----"
            return key
        
        # Priority 2: File
        key_path = Path(self.ALIPAY_PRIVATE_KEY_PATH)
        if key_path.exists():
            return key_path.read_text(encoding="utf-8")
        
        raise FileNotFoundError(
            f"Alipay private key not found. Set ALIPAY_PRIVATE_KEY env var or "
            f"place key file at {key_path}"
        )
    
    def get_alipay_public_key(self) -> str:
        """Read Alipay public key - env var takes priority over file"""
        # Priority 1: Environment variable
        if self.ALIPAY_PUBLIC_KEY:
            key = self.ALIPAY_PUBLIC_KEY
            if not key.startswith("-----"):
                key = f"-----BEGIN PUBLIC KEY-----\n{key}\n-----END PUBLIC KEY-----"
            return key
        
        # Priority 2: File
        key_path = Path(self.ALIPAY_PUBLIC_KEY_PATH)
        if key_path.exists():
            return key_path.read_text(encoding="utf-8")
        
        raise FileNotFoundError(
            f"Alipay public key not found. Set ALIPAY_PUBLIC_KEY env var or "
            f"place key file at {key_path}"
        )

@lru_cache()
def get_settings() -> Settings:
    """Get cached settings"""
    return Settings()
