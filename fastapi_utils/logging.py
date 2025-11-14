"""
Logging utilities with predefined formats and configurations.
"""

import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler

# Predefined log formats
LOG_FORMATS = {
    "standard": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "detailed": "%(asctime)s - %(name)s - %(levelname)s - %(module)s - %(funcName)s - %(lineno)d - %(message)s",
    "json": "%(asctime)s | %(levelname)s | %(name)s | %(module)s | %(funcName)s | %(lineno)d | %(message)s",
    "simple": "%(levelname)s - %(message)s",
    "colored": "\033[%(levelno)d;%(color_code)dm%(asctime)s - %(name)s - %(levelname)s - %(message)s\033[0m",
}


def setup_logger(
    name: str,
    level: int = logging.INFO,
    format_type: str = "standard",
    log_file: Optional[str] = None,
    console_output: bool = True,
    max_bytes: int = 10485760,  # 10MB
    backup_count: int = 5
) -> logging.Logger:
    """
    Setup a logger with specified configuration.
    
    Args:
        name: Logger name
        level: Logging level (logging.DEBUG, INFO, WARNING, ERROR, CRITICAL)
        format_type: Format type from LOG_FORMATS dict
        log_file: Optional path to log file
        console_output: Whether to output logs to console
        max_bytes: Maximum size of log file before rotation (for RotatingFileHandler)
        backup_count: Number of backup log files to keep
    
    Returns:
        logging.Logger: Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Remove existing handlers
    logger.handlers = []
    
    # Get format string
    log_format = LOG_FORMATS.get(format_type, LOG_FORMATS["standard"])
    
    # Console handler
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level)
        console_formatter = logging.Formatter(log_format)
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
    
    # File handler
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=max_bytes,
            backupCount=backup_count
        )
        file_handler.setLevel(level)
        file_formatter = logging.Formatter(log_format)
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)
    
    return logger


def setup_file_logger(
    name: str,
    log_file: str,
    level: int = logging.INFO,
    format_type: str = "detailed",
    when: str = "midnight",
    interval: int = 1,
    backup_count: int = 30
) -> logging.Logger:
    """
    Setup a logger with time-based rotating file handler.
    
    Args:
        name: Logger name
        log_file: Path to log file
        level: Logging level
        format_type: Format type from LOG_FORMATS dict
        when: When to rotate ('S', 'M', 'H', 'D', 'W0'-'W6', 'midnight')
        interval: Interval of rotation
        backup_count: Number of backup log files to keep
    
    Returns:
        logging.Logger: Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Remove existing handlers
    logger.handlers = []
    
    # Get format string
    log_format = LOG_FORMATS.get(format_type, LOG_FORMATS["detailed"])
    
    # Create log directory if it doesn't exist
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Time-based rotating file handler
    file_handler = TimedRotatingFileHandler(
        log_file,
        when=when,
        interval=interval,
        backupCount=backup_count,
        encoding='utf-8'
    )
    file_handler.setLevel(level)
    file_formatter = logging.Formatter(log_format)
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)
    
    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Get an existing logger or create a new one with default settings.
    
    Args:
        name: Logger name
    
    Returns:
        logging.Logger: Logger instance
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger = setup_logger(name)
    return logger

