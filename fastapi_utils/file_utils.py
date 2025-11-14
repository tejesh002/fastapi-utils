"""
File utilities for common file operations.
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Union


def get_file_size(file_path: Union[str, Path], human_readable: bool = False) -> Union[int, str]:
    """
    Get file size in bytes or human-readable format.
    
    Args:
        file_path: Path to the file
        human_readable: If True, return human-readable format (e.g., "1.5 MB")
    
    Returns:
        int or str: File size in bytes or human-readable string
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    size = path.stat().st_size
    
    if human_readable:
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} PB"
    
    return size


def get_file_extension(file_path: Union[str, Path]) -> str:
    """
    Get file extension (without the dot).
    
    Args:
        file_path: Path to the file
    
    Returns:
        str: File extension (lowercase, without dot)
    """
    return Path(file_path).suffix.lstrip('.').lower()


def validate_file_extension(
    file_path: Union[str, Path],
    allowed_extensions: List[str]
) -> bool:
    """
    Validate if file has an allowed extension.
    
    Args:
        file_path: Path to the file
        allowed_extensions: List of allowed extensions (with or without dots)
    
    Returns:
        bool: True if extension is allowed, False otherwise
    """
    extension = get_file_extension(file_path)
    # Normalize allowed extensions (remove dots and convert to lowercase)
    allowed = [ext.lstrip('.').lower() for ext in allowed_extensions]
    return extension in allowed


def read_json_file(file_path: Union[str, Path]) -> Union[Dict, List]:
    """
    Read and parse a JSON file.
    
    Args:
        file_path: Path to the JSON file
    
    Returns:
        dict or list: Parsed JSON data
    
    Raises:
        FileNotFoundError: If file doesn't exist
        json.JSONDecodeError: If file contains invalid JSON
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def write_json_file(
    data: Union[Dict, List],
    file_path: Union[str, Path],
    indent: int = 2,
    ensure_ascii: bool = False
) -> None:
    """
    Write data to a JSON file.
    
    Args:
        data: Data to write (dict or list)
        file_path: Path to the JSON file
        indent: Indentation level for pretty printing
        ensure_ascii: If True, escape non-ASCII characters
    """
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=indent, ensure_ascii=ensure_ascii)

