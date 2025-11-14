"""
Example usage of fastapi-utils package.
"""

import logging
from fastapi_utils import (
    # Crypto
    encrypt, decrypt, generate_key, hash_password, verify_password,
    # Logging
    setup_logger,
    # DateTime
    now_utc, format_datetime, time_ago,
    # String Utils
    generate_random_string, slugify, camel_to_snake,
    # Validation
    validate_email, validate_phone, validate_url,
    # File Utils
    read_json_file, write_json_file,
)


def example_crypto():
    """Example: Encryption and password hashing."""
    print("\n=== Crypto Examples ===")
    
    # Generate encryption key
    key = generate_key()
    print(f"Generated key: {key.decode()[:20]}...")
    
    # Encrypt data
    data = "Sensitive information"
    encrypted = encrypt(data, key)
    print(f"Encrypted: {encrypted[:50]}...")
    
    # Decrypt data
    decrypted = decrypt(encrypted, key)
    print(f"Decrypted: {decrypted}")
    
    # Password hashing
    password = "my_secure_password"
    hashed = hash_password(password)
    print(f"Password hashed: {hashed[:30]}...")
    
    # Verify password
    is_valid = verify_password(password, hashed)
    print(f"Password verification: {is_valid}")


def example_logging():
    """Example: Logging setup."""
    print("\n=== Logging Examples ===")
    
    # Setup logger
    logger = setup_logger(
        name="example_app",
        level=logging.INFO,
        format_type="detailed"
    )
    
    logger.info("This is an info message")
    logger.warning("This is a warning message")
    logger.error("This is an error message")


def example_datetime():
    """Example: DateTime utilities."""
    print("\n=== DateTime Examples ===")
    
    # Get current UTC time
    now = now_utc()
    print(f"Current UTC time: {now}")
    
    # Format datetime
    formatted = format_datetime(now, format_str="%Y-%m-%d %H:%M:%S")
    print(f"Formatted: {formatted}")
    
    # Time ago
    from datetime import timedelta
    past_time = now - timedelta(hours=2)
    ago = time_ago(past_time)
    print(f"Time ago: {ago}")


def example_string_utils():
    """Example: String utilities."""
    print("\n=== String Utils Examples ===")
    
    # Generate random string
    random_str = generate_random_string(16)
    print(f"Random string: {random_str}")
    
    # Slugify
    slug = slugify("Hello World! This is a Test")
    print(f"Slugified: {slug}")
    
    # Case conversion
    snake = camel_to_snake("CamelCaseString")
    print(f"CamelCase to snake_case: {snake}")


def example_validation():
    """Example: Validation utilities."""
    print("\n=== Validation Examples ===")
    
    # Email validation
    emails = ["user@example.com", "invalid-email", "test@domain.co.uk"]
    for email in emails:
        is_valid = validate_email(email)
        print(f"Email '{email}': {is_valid}")
    
    # Phone validation
    phones = ["+1234567890", "123-456-7890", "invalid"]
    for phone in phones:
        is_valid = validate_phone(phone)
        print(f"Phone '{phone}': {is_valid}")
    
    # URL validation
    urls = ["https://example.com", "http://test.org", "not-a-url"]
    for url in urls:
        is_valid = validate_url(url)
        print(f"URL '{url}': {is_valid}")


def example_file_utils():
    """Example: File utilities."""
    print("\n=== File Utils Examples ===")
    
    # Write JSON file
    data = {
        "name": "Example",
        "version": "1.0.0",
        "items": [1, 2, 3]
    }
    write_json_file(data, "example_config.json")
    print("Created example_config.json")
    
    # Read JSON file
    try:
        loaded_data = read_json_file("example_config.json")
        print(f"Loaded data: {loaded_data}")
    except FileNotFoundError:
        print("File not found")


if __name__ == "__main__":
    example_crypto()
    example_logging()
    example_datetime()
    example_string_utils()
    example_validation()
    example_file_utils()

