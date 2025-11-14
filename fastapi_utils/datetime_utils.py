"""
DateTime utilities for common date and time operations.
"""

from datetime import datetime, timedelta, timezone
from typing import Optional
from dateutil import parser


def now_utc() -> datetime:
    """
    Get current UTC datetime.
    
    Returns:
        datetime: Current UTC datetime
    """
    return datetime.now(timezone.utc)


def format_datetime(
    dt: datetime,
    format_str: str = "%Y-%m-%d %H:%M:%S",
    timezone_name: Optional[str] = None
) -> str:
    """
    Format datetime to string.
    
    Args:
        dt: Datetime object
        format_str: Format string (default: "%Y-%m-%d %H:%M:%S")
        timezone_name: Optional timezone name for conversion
    
    Returns:
        str: Formatted datetime string
    """
    if timezone_name:
        import pytz
        tz = pytz.timezone(timezone_name)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        dt = dt.astimezone(tz)
    
    return dt.strftime(format_str)


def parse_datetime(
    date_string: str,
    default: Optional[datetime] = None
) -> datetime:
    """
    Parse datetime from string with flexible format support.
    
    Args:
        date_string: String to parse
        default: Default datetime if parsing fails
    
    Returns:
        datetime: Parsed datetime object
    
    Raises:
        ValueError: If parsing fails and no default provided
    """
    try:
        return parser.parse(date_string)
    except (ValueError, TypeError):
        if default is not None:
            return default
        raise ValueError(f"Unable to parse date string: {date_string}")


def add_days(dt: datetime, days: int) -> datetime:
    """
    Add days to a datetime.
    
    Args:
        dt: Datetime object
        days: Number of days to add (can be negative)
    
    Returns:
        datetime: New datetime object
    """
    return dt + timedelta(days=days)


def add_hours(dt: datetime, hours: int) -> datetime:
    """
    Add hours to a datetime.
    
    Args:
        dt: Datetime object
        hours: Number of hours to add (can be negative)
    
    Returns:
        datetime: New datetime object
    """
    return dt + timedelta(hours=hours)


def time_ago(dt: datetime) -> str:
    """
    Get human-readable time ago string.
    
    Args:
        dt: Datetime object
    
    Returns:
        str: Human-readable time ago string (e.g., "2 hours ago", "3 days ago")
    """
    now = now_utc() if dt.tzinfo else datetime.now()
    if dt.tzinfo and not now.tzinfo:
        now = now.replace(tzinfo=timezone.utc)
    elif not dt.tzinfo and now.tzinfo:
        dt = dt.replace(tzinfo=timezone.utc)
    
    delta = now - dt
    
    if delta.total_seconds() < 60:
        seconds = int(delta.total_seconds())
        return f"{seconds} second{'s' if seconds != 1 else ''} ago"
    elif delta.total_seconds() < 3600:
        minutes = int(delta.total_seconds() / 60)
        return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
    elif delta.total_seconds() < 86400:
        hours = int(delta.total_seconds() / 3600)
        return f"{hours} hour{'s' if hours != 1 else ''} ago"
    elif delta.days < 30:
        days = delta.days
        return f"{days} day{'s' if days != 1 else ''} ago"
    elif delta.days < 365:
        months = int(delta.days / 30)
        return f"{months} month{'s' if months != 1 else ''} ago"
    else:
        years = int(delta.days / 365)
        return f"{years} year{'s' if years != 1 else ''} ago"

