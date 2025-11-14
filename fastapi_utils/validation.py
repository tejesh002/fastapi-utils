"""
Validation utilities for common data validation tasks.
"""

import re
from typing import List, Optional
from urllib.parse import urlparse


def validate_email(email: str) -> bool:
    """
    Validate email address format.
    
    Args:
        email: Email address to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone: str, country_code: Optional[str] = None) -> bool:
    """
    Validate phone number format.
    
    Args:
        phone: Phone number to validate
        country_code: Optional country code for validation
    
    Returns:
        bool: True if valid, False otherwise
    """
    # Remove common separators
    phone = re.sub(r'[\s\-\(\)\+]', '', phone)
    
    # Basic validation: 10-15 digits
    if not re.match(r'^\d{10,15}$', phone):
        return False
    
    # Country-specific validation can be added here
    if country_code:
        if country_code == "US" and not re.match(r'^1?\d{10}$', phone):
            return False
    
    return True


def validate_url(url: str, allowed_schemes: List[str] = None) -> bool:
    """
    Validate URL format.
    
    Args:
        url: URL to validate
        allowed_schemes: List of allowed URL schemes (default: ['http', 'https'])
    
    Returns:
        bool: True if valid, False otherwise
    """
    if allowed_schemes is None:
        allowed_schemes = ['http', 'https']
    
    try:
        result = urlparse(url)
        return all([
            result.scheme in allowed_schemes,
            result.netloc != ''
        ])
    except Exception:
        return False


def sanitize_input(text: str, max_length: Optional[int] = None) -> str:
    """
    Sanitize user input by removing potentially dangerous characters.
    
    Args:
        text: Text to sanitize
        max_length: Optional maximum length
    
    Returns:
        str: Sanitized text
    """
    # Remove null bytes
    text = text.replace('\x00', '')
    
    # Remove control characters (except newlines and tabs)
    text = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', text)
    
    # Trim whitespace
    text = text.strip()
    
    # Truncate if max_length is specified
    if max_length and len(text) > max_length:
        text = text[:max_length]
    
    return text

