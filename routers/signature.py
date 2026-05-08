"""
Alipay signature verification and signing utilities
"""

import base64
import hashlib
import rsa
from typing import Dict, Any, Optional
from utils.config import get_settings
from utils.logger import logger

def verify_alipay_signature(
    params: Dict[str, Any], 
    sign: str, 
    sign_type: str = "RSA2"
) -> bool:
    """
    Verify Alipay signature
    
    Args:
        params: Parameters to verify
        sign: Signature to verify
        sign_type: Signature type (RSA, RSA2)
    
    Returns:
        True if signature is valid, False otherwise
    """
    try:
        settings = get_settings()
        public_key = settings.get_alipay_public_key()
        
        # Remove sign from params for verification
        params_to_sign = {k: v for k, v in params.items() if k != "sign"}
        
        # Build sign string (same as Alipay format)
        sign_string = "&".join([
            f"{k}={v}" for k, v in sorted(params_to_sign.items())
        ])
        
        # Decode signature
        signature = base64.b64decode(sign)
        
        # Verify with RSA
        if sign_type == "RSA2":
            key = rsa.PublicKey.load_pkcs1_openssl_pem(public_key.encode())
        else:
            key = rsa.PublicKey.load_pkcs1(public_key.encode())
        
        result = rsa.verify(sign_string.encode(), signature, key)
        
        logger.info("Signature verification successful")
        return result == "SHA-256" if sign_type == "RSA2" else result == "SHA-1"
        
    except Exception as e:
        logger.error(f"Signature verification failed: {e}")
        return False

def sign_response(
    data: Dict[str, Any], 
    sign_type: str = "RSA2"
) -> Dict[str, Any]:
    """
    Sign response data with Alipay signature
    
    Args:
        data: Response data to sign
        sign_type: Signature type (RSA, RSA2)
    
    Returns:
        Data with signature added
    """
    try:
        settings = get_settings()
        private_key = settings.get_alipay_private_key()
        
        # Build sign string
        sign_string = "&".join([
            f"{k}={v}" for k, v in sorted(data.items()) if k != "sign"
        ])
        
        # Sign with RSA
        if sign_type == "RSA2":
            hash_func = "SHA-256"
            key = rsa.PrivateKey.load_pkcs1(private_key.encode())
        else:
            hash_func = "SHA-1"
            key = rsa.PrivateKey.load_pkcs1(private_key.encode())
        
        signature = rsa.sign(sign_string.encode(), key, hash_func)
        sign_b64 = base64.b64encode(signature).decode()
        
        result = data.copy()
        result["sign"] = sign_b64
        
        logger.info("Response signed successfully")
        return result
        
    except Exception as e:
        logger.error(f"Response signing failed: {e}")
        return data
