"""Utility functions for HTML parsing and data cleaning."""

import json
import re
from datetime import date, time
from typing import Optional, Dict, Any
from selectolax.parser import HTMLParser
from bs4 import BeautifulSoup

from .exceptions import UnknownDirectionError, ParsingError
from .models import FerryDirection


def clean_text(text: str) -> str:
    """Clean and normalize text content."""
    if not text:
        return ""
    # Remove non-breaking spaces and normalize whitespace
    cleaned = re.sub(r'\u00A0', ' ', str(text))
    cleaned = re.sub(r'\s+', ' ', cleaned)
    return cleaned.strip()


def parse_time(time_str: str) -> Optional[time]:
    """Parse time string into time object."""
    if not time_str or time_str.strip() == "":
        return None
    
    time_str = time_str.strip()
    # Handle HH:MM format
    if re.match(r'^\d{1,2}:\d{2}$', time_str):
        try:
            hour, minute = map(int, time_str.split(':'))
            return time(hour=hour, minute=minute)
        except ValueError:
            return None
    
    return None


def parse_date(date_str: str) -> Optional[date]:
    """Parse date string into date object."""
    if not date_str or date_str.strip() == "":
        return None
    
    date_str = date_str.strip()
    # Handle YYYYMMDD format
    if re.match(r'^\d{8}$', date_str):
        try:
            year = int(date_str[:4])
            month = int(date_str[4:6])
            day = int(date_str[6:8])
            return date(year=year, month=month, day=day)
        except ValueError:
            return None
    
    return None


def infer_direction(html: str) -> FerryDirection:
    """Infer ferry direction from HTML content."""
    parser = HTMLParser(html)
    
    # Try to find direction in title or h1 tags
    title = parser.css_first("title")
    if title:
        title_text = clean_text(title.text())
        if "departure" in title_text.lower():
            return FerryDirection.DEPARTURE
        elif "arrival" in title_text.lower():
            return FerryDirection.ARRIVAL
    
    h1 = parser.css_first("h1")
    if h1:
        h1_text = clean_text(h1.text())
        if "departure" in h1_text.lower():
            return FerryDirection.DEPARTURE
        elif "arrival" in h1_text.lower():
            return FerryDirection.ARRIVAL
    
    # Try to find in any text content
    body_text = clean_text(parser.text())
    if "departure" in body_text.lower():
        return FerryDirection.DEPARTURE
    elif "arrival" in body_text.lower():
        return FerryDirection.ARRIVAL
    
    raise UnknownDirectionError("Could not determine direction from HTML content")


def extract_json_data(html: str) -> list[Dict[str, Any]]:
    """Extract JSON data from hidden paragraph element."""
    parser = HTMLParser(html)
    
    # Look for hidden paragraph with JSON data
    hidden_p = parser.css_first('p[style*="display: none"]')
    if not hidden_p:
        raise ParsingError("Could not find hidden paragraph with JSON data")
    
    json_text = clean_text(hidden_p.text())
    if not json_text.startswith('['):
        raise ParsingError("Invalid JSON format in hidden paragraph")
    
    try:
        data = json.loads(json_text)
        if not isinstance(data, list):
            raise ParsingError("Expected JSON array")
        return data
    except json.JSONDecodeError as e:
        raise ParsingError(f"Failed to parse JSON: {e}") 