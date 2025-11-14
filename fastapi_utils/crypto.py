"""
Cryptography utilities for encryption, decryption, and password hashing.
"""

import os
import base64
from typing import Optional
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from passlib.context import CryptContext

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def generate_key(password: Optional[bytes] = None, salt: Optional[bytes] = None) -> bytes:
    """
    Generate an encryption key.
    
    Args:
        password: Optional password for key derivation. If None, generates a random key.
        salt: Optional salt for key derivation. If None, generates a random salt.
    
    Returns:
        bytes: Encryption key
    """
    if password is None:
        return Fernet.generate_key()
    
    if salt is None:
        salt = os.urandom(16)
    
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password))
    return key


def encrypt(data: str, key: bytes) -> str:
    """
    Encrypt a string using Fernet symmetric encryption.
    
    Args:
        data: String to encrypt
        key: Encryption key (use generate_key() to create one)
    
    Returns:
        str: Encrypted data as base64-encoded string
    """
    f = Fernet(key)
    encrypted = f.encrypt(data.encode())
    return encrypted.decode()


def decrypt(encrypted_data: str, key: bytes) -> str:
    """
    Decrypt a string encrypted with Fernet.
    
    Args:
        encrypted_data: Base64-encoded encrypted string
        key: Encryption key used for encryption
    
    Returns:
        str: Decrypted string
    
    Raises:
        Exception: If decryption fails (invalid key or corrupted data)
    """
    f = Fernet(key)
    decrypted = f.decrypt(encrypted_data.encode())
    return decrypted.decode()


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.
    
    Args:
        password: Plain text password
    
    Returns:
        str: Hashed password
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against a hash.
    
    Args:
        plain_password: Plain text password to verify
        hashed_password: Hashed password to compare against
    
    Returns:
        bool: True if password matches, False otherwise
    """
    return pwd_context.verify(plain_password, hashed_password)

