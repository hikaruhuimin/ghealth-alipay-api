"""
Alipay RSA key generation script

Run this script to generate new RSA keys for Alipay integration.
"""
import os
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend

def generate_keys():
    """Generate RSA key pair for Alipay"""
    # Generate private key
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )
    
    # Save private key
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS1,
        encryption_algorithm=serialization.NoEncryption()
    )
    
    private_key_path = os.path.join(os.path.dirname(__file__), "支付宝AI收", "app_private_key.pem")
    with open(private_key_path, "wb") as f:
        f.write(private_pem)
    print(f"Private key saved to: {private_key_path}")
    
    # Generate public key
    public_key = private_key.public_key()
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.PKCS1
    )
    
    public_key_path = os.path.join(os.path.dirname(__file__), "支付宝AI收", "alipay_public_key.pem")
    with open(public_key_path, "wb") as f:
        f.write(public_pem)
    print(f"Public key saved to: {public_key_path}")
    
    print("\n" + "="*60)
    print("IMPORTANT: Upload the PUBLIC KEY to Alipay Open Platform!")
    print("="*60)
    print("\nPublic key content:")
    print(public_pem.decode())

if __name__ == "__main__":
    generate_keys()
