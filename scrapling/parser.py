"""Main parser module for ferry schedule HTML."""

import logging
from typing import List, Optional, Tuple
from datetime import date
from pydantic import ValidationError as PydanticValidationError

from .models import FerryRow, FerryDirection
from .utils import extract_json_data, parse_date, parse_time, infer_direction, clean_text
from .exceptions import ValidationError, ParsingError, UnknownDirectionError

logger = logging.getLogger(__name__)


def parse_schedule_html(
    html: str, 
    direction: Optional[FerryDirection] = None,
    skip_errors: bool = False,
    date_range: Optional[Tuple[date, date]] = None
) -> List[FerryRow]:
    """
    Parse ferry schedule HTML into a list of FerryRow objects.
    
    Args:
        html: Raw HTML string from the ferry schedule page
        direction: Ferry direction (departure/arrival). If None, will be inferred
        skip_errors: If True, skip invalid rows and log errors instead of raising
        
    Returns:
        List of FerryRow objects
        
    Raises:
        UnknownDirectionError: If direction cannot be inferred
        ParsingError: If HTML parsing fails
        ValidationError: If row validation fails (unless skip_errors=True)
    """
    if not html or not html.strip():
        raise ParsingError("Empty HTML content provided")
    
    # Infer direction if not provided
    if direction is None:
        try:
            direction = infer_direction(html)
        except Exception as e:
            raise UnknownDirectionError(f"Failed to infer direction: {e}")
    
    # Extract JSON data from hidden paragraph
    try:
        json_data = extract_json_data(html)
    except Exception as e:
        raise ParsingError(f"Failed to extract JSON data: {e}")
    
    ferry_rows = []
    
    for item in json_data:
        try:
            # Extract and validate required fields
            trip_id = clean_text(item.get("trip_code", ""))
            if not trip_id:
                if skip_errors:
                    logger.warning("Skipping row with empty trip_code")
                    continue
                else:
                    raise ValidationError("Missing trip_code", item)
            
            # Parse date and time
            trip_date_str = item.get("trip_date", "")
            trip_date = parse_date(trip_date_str)
            if not trip_date:
                if skip_errors:
                    logger.warning(f"Skipping row with invalid date: {trip_date_str}")
                    continue
                else:
                    raise ValidationError(f"Invalid trip_date: {trip_date_str}", item)
            
            # Use scheduled departure time as the main time
            time_str = item.get("stb", "") or item.get("stu", "")
            trip_time = parse_time(time_str)
            if not trip_time:
                if skip_errors:
                    logger.warning(f"Skipping row with invalid time: {time_str}")
                    continue
                else:
                    raise ValidationError(f"Invalid time: {time_str}", item)
            
            # Create FerryRow object
            ferry_data = {
                "direction": direction,
                "date": trip_date,
                "time": trip_time,
                "trip_code": trip_id,
                "ferry_operator": clean_text(item.get("ferry_operator", "")),
                "origin": clean_text(item.get("origin", "")),
                "destination": clean_text(item.get("destination", "")),
                "departure_status": item.get("departure_status", ""),
                "vessel_name": clean_text(item.get("vessel_name", "")),
                "boarding_time": item.get("boarding_time"),
                "boarding_close_time": item.get("boarding_close_time"),
                "stb": item.get("stb"),
                "atb": item.get("atb"),
                "etb": item.get("etb"),
                "eta": item.get("eta"),
            }
            
            ferry_row = FerryRow(**ferry_data)
            ferry_rows.append(ferry_row)
            
        except PydanticValidationError as e:
            if skip_errors:
                logger.warning(f"Validation error for row {item.get('trip_code', 'unknown')}: {e}")
                continue
            else:
                raise ValidationError(f"Validation failed: {e}", item)
        except Exception as e:
            if skip_errors:
                logger.warning(f"Unexpected error processing row: {e}")
                continue
            else:
                raise ValidationError(f"Processing error: {e}", item)
    
    # Filter by date range if provided
    if date_range:
        start_date, end_date = date_range
        ferry_rows = [row for row in ferry_rows if start_date <= row.date <= end_date]
        logger.info(f"Filtered to {len(ferry_rows)} rows within date range {start_date} to {end_date}")
    
    logger.info(f"Successfully parsed {len(ferry_rows)} ferry rows")
    return ferry_rows 