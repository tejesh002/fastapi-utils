"""
String manipulation utilities.
"""

import re
import secrets
import string
from typing import Optional


def generate_random_string(
    length: int = 32,
    include_digits: bool = True,
    include_uppercase: bool = True,
    include_lowercase: bool = True,
    include_special: bool = False
) -> str:
    """
    Generate a random string.
    
    Args:
        length: Length of the string
        include_digits: Include digits (0-9)
        include_uppercase: Include uppercase letters (A-Z)
        include_lowercase: Include lowercase letters (a-z)
        include_special: Include special characters
    
    Returns:
        str: Random string
    """
    characters = ""
    if include_lowercase:
        characters += string.ascii_lowercase
    if include_uppercase:
        characters += string.ascii_uppercase
    if include_digits:
        characters += string.digits
    if include_special:
        characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    if not characters:
        raise ValueError("At least one character set must be included")
    
    return ''.join(secrets.choice(characters) for _ in range(length))


def slugify(text: str, separator: str = "-", max_length: Optional[int] = None) -> str:
    """
    Convert a string to a URL-friendly slug.
    
    Args:
        text: Text to slugify
        separator: Separator character (default: "-")
        max_length: Maximum length of the slug
    
    Returns:
        str: Slugified string
    """
    # Convert to lowercase
    text = text.lower()
    
    # Replace spaces and underscores with separator
    text = re.sub(r'[\s_]+', separator, text)
    
    # Remove all non-alphanumeric characters except separator
    text = re.sub(r'[^a-z0-9' + re.escape(separator) + ']+', '', text)
    
    # Remove multiple separators
    text = re.sub(re.escape(separator) + '+', separator, text)
    
    # Remove leading/trailing separators
    text = text.strip(separator)
    
    # Truncate if max_length is specified
    if max_length and len(text) > max_length:
        text = text[:max_length].rstrip(separator)
    
    return text


def camel_to_snake(text: str) -> str:
    """
    Convert CamelCase to snake_case.
    
    Args:
        text: CamelCase string
    
    Returns:
        str: snake_case string
    """
    # Insert underscore before uppercase letters
    text = re.sub(r'(?<!^)(?=[A-Z])', '_', text)
    return text.lower()


def snake_to_camel(text: str, capitalize_first: bool = False) -> str:
    """
    Convert snake_case to CamelCase.
    
    Args:
        text: snake_case string
        capitalize_first: Whether to capitalize the first letter
    
    Returns:
        str: CamelCase string
    """
    components = text.split('_')
    if capitalize_first:
        return ''.join(word.capitalize() for word in components)
    else:
        return components[0] + ''.join(word.capitalize() for word in components[1:])


def truncate_string(text: str, max_length: int, suffix: str = "...") -> str:
    """
    Truncate a string to a maximum length.
    
    Args:
        text: String to truncate
        max_length: Maximum length
        suffix: Suffix to append if truncated
    
    Returns:
        str: Truncated string
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)] + suffix

