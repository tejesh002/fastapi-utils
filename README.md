# FastAPI Utils

A comprehensive collection of common utility functions for FastAPI and Python development. This package provides ready-to-use functions for encryption, logging, datetime handling, string manipulation, validation, and file operations.

## Features

- 🔐 **Cryptography**: Encryption, decryption, password hashing
- 📝 **Logging**: Preconfigured logging formats and handlers
- 📅 **DateTime**: Common datetime operations and formatting
- 🔤 **String Utils**: String manipulation and conversion utilities
- ✅ **Validation**: Email, phone, URL validation and input sanitization
- 📁 **File Utils**: File operations and JSON handling

## Installation

### Quick Install (Recommended)

**Linux/macOS:**
```bash
chmod +x install.sh
./install.sh
```

**Windows:**
```cmd
install.bat
```

### Manual Installation

#### 1. Create Virtual Environment (Recommended)

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

#### 2. Install Dependencies and Package

```bash
pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

Or install with development dependencies:

```bash
pip install -e ".[dev]"
```

For detailed installation instructions, see [INSTALL.md](INSTALL.md).

## Quick Start

```python
from fastapi_utils import (
    encrypt, decrypt,
    setup_logger,
    now_utc, format_datetime,
    validate_email, validate_phone,
    generate_random_string
)

# Encryption
from fastapi_utils import generate_key
key = generate_key()
encrypted = encrypt("sensitive data", key)
decrypted = decrypt(encrypted, key)

# Logging
logger = setup_logger("my_app", level=logging.INFO)
logger.info("Application started")

# DateTime
current_time = now_utc()
formatted = format_datetime(current_time)

# Validation
if validate_email("user@example.com"):
    print("Valid email")

# String utilities
random_token = generate_random_string(32)
```

## Usage Examples

### Encryption & Decryption

```python
from fastapi_utils import encrypt, decrypt, generate_key

# Generate a key
key = generate_key()

# Encrypt data
data = "Hello, World!"
encrypted = encrypt(data, key)
print(f"Encrypted: {encrypted}")

# Decrypt data
decrypted = decrypt(encrypted, key)
print(f"Decrypted: {decrypted}")
```

### Password Hashing

```python
from fastapi_utils import hash_password, verify_password

# Hash a password
password = "my_secure_password"
hashed = hash_password(password)

# Verify a password
if verify_password(password, hashed):
    print("Password is correct!")
```

### Logging

```python
import logging
from fastapi_utils import setup_logger, setup_file_logger

# Setup console logger
logger = setup_logger(
    name="my_app",
    level=logging.INFO,
    format_type="detailed"
)

logger.info("Application started")
logger.error("An error occurred")

# Setup file logger with rotation
file_logger = setup_file_logger(
    name="file_app",
    log_file="logs/app.log",
    when="midnight",
    backup_count=30
)
```

### DateTime Utilities

```python
from fastapi_utils import (
    now_utc, format_datetime, parse_datetime,
    add_days, add_hours, time_ago
)

# Get current UTC time
now = now_utc()

# Format datetime
formatted = format_datetime(now, format_str="%Y-%m-%d %H:%M:%S")

# Parse datetime string
dt = parse_datetime("2024-01-01 12:00:00")

# Add time
future = add_days(now, 7)
future_hour = add_hours(now, 2)

# Human-readable time ago
ago = time_ago(dt)  # e.g., "2 hours ago"
```

### String Utilities

```python
from fastapi_utils import (
    generate_random_string,
    slugify,
    camel_to_snake,
    snake_to_camel,
    truncate_string
)

# Generate random string
token = generate_random_string(32, include_special=True)

# Slugify
slug = slugify("Hello World!")  # "hello-world"

# Case conversion
snake = camel_to_snake("CamelCase")  # "camel_case"
camel = snake_to_camel("snake_case")  # "snakeCase"

# Truncate
short = truncate_string("Very long string", 10)  # "Very lo..."
```

### Validation

```python
from fastapi_utils import (
    validate_email,
    validate_phone,
    validate_url,
    sanitize_input
)

# Email validation
if validate_email("user@example.com"):
    print("Valid email")

# Phone validation
if validate_phone("+1234567890", country_code="US"):
    print("Valid phone")

# URL validation
if validate_url("https://example.com"):
    print("Valid URL")

# Sanitize input
safe_input = sanitize_input("user input\n\t", max_length=100)
```

### File Utilities

```python
from fastapi_utils import (
    get_file_size,
    get_file_extension,
    validate_file_extension,
    read_json_file,
    write_json_file
)

# Get file size
size = get_file_size("file.txt", human_readable=True)  # "1.5 MB"

# Check file extension
ext = get_file_extension("document.pdf")  # "pdf"

# Validate extension
if validate_file_extension("image.jpg", ["jpg", "png", "gif"]):
    print("Valid image file")

# JSON operations
data = read_json_file("config.json")
write_json_file({"key": "value"}, "output.json")
```

## Module Reference

### Crypto Module (`fastapi_utils.crypto`)

- `generate_key()` - Generate encryption key
- `encrypt(data, key)` - Encrypt string data
- `decrypt(encrypted_data, key)` - Decrypt string data
- `hash_password(password)` - Hash password using bcrypt
- `verify_password(plain_password, hashed_password)` - Verify password

### Logging Module (`fastapi_utils.logging`)

- `setup_logger()` - Setup logger with console/file output
- `setup_file_logger()` - Setup time-based rotating file logger
- `get_logger()` - Get or create logger instance

### DateTime Module (`fastapi_utils.datetime_utils`)

- `now_utc()` - Get current UTC datetime
- `format_datetime()` - Format datetime to string
- `parse_datetime()` - Parse datetime from string
- `add_days()` - Add days to datetime
- `add_hours()` - Add hours to datetime
- `time_ago()` - Get human-readable time ago string

### String Utils Module (`fastapi_utils.string_utils`)

- `generate_random_string()` - Generate random string
- `slugify()` - Convert to URL-friendly slug
- `camel_to_snake()` - Convert CamelCase to snake_case
- `snake_to_camel()` - Convert snake_case to CamelCase
- `truncate_string()` - Truncate string with suffix

### Validation Module (`fastapi_utils.validation`)

- `validate_email()` - Validate email format
- `validate_phone()` - Validate phone number
- `validate_url()` - Validate URL format
- `sanitize_input()` - Sanitize user input

### File Utils Module (`fastapi_utils.file_utils`)

- `get_file_size()` - Get file size
- `get_file_extension()` - Get file extension
- `validate_file_extension()` - Validate file extension
- `read_json_file()` - Read JSON file
- `write_json_file()` - Write JSON file

## Requirements

- Python >= 3.8
- cryptography >= 41.0.0
- passlib[bcrypt] >= 1.7.4
- python-dateutil >= 2.8.2

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

