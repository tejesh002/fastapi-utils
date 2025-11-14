"""
FastAPI Utils - A collection of common utility functions for development.
"""

from fastapi_utils.crypto import encrypt, decrypt, generate_key, hash_password, verify_password
from fastapi_utils.logging import setup_logger, get_logger, setup_file_logger
from fastapi_utils.datetime_utils import (
    now_utc,
    format_datetime,
    parse_datetime,
    add_days,
    add_hours,
    time_ago
)
from fastapi_utils.string_utils import (
    generate_random_string,
    slugify,
    camel_to_snake,
    snake_to_camel,
    truncate_string
)
from fastapi_utils.validation import (
    validate_email,
    validate_phone,
    validate_url,
    sanitize_input
)
from fastapi_utils.file_utils import (
    get_file_size,
    get_file_extension,
    validate_file_extension,
    read_json_file,
    write_json_file
)

__version__ = "0.1.0"
__all__ = [
    # Crypto
    "encrypt",
    "decrypt",
    "generate_key",
    "hash_password",
    "verify_password",
    # Logging
    "setup_logger",
    "get_logger",
    "setup_file_logger",
    # DateTime
    "now_utc",
    "format_datetime",
    "parse_datetime",
    "add_days",
    "add_hours",
    "time_ago",
    # String Utils
    "generate_random_string",
    "slugify",
    "camel_to_snake",
    "snake_to_camel",
    "truncate_string",
    # Validation
    "validate_email",
    "validate_phone",
    "validate_url",
    "sanitize_input",
    # File Utils
    "get_file_size",
    "get_file_extension",
    "validate_file_extension",
    "read_json_file",
    "write_json_file",
]

