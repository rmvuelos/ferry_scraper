"""Pydantic models for ferry schedule data validation."""

from datetime import date, time
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class FerryDirection(str, Enum):
    """Enumeration for ferry directions."""
    DEPARTURE = "departure"
    ARRIVAL = "arrival"


class FerryStatus(str, Enum):
    """Enumeration for ferry status values."""
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"
    ARRIVED = "ARRIVED"


class FerryRow(BaseModel):
    """Pydantic model for a single ferry schedule row."""
    
    direction: FerryDirection
    date: date
    time: time
    trip_id: str = Field(..., alias="trip_code")
    operator: str = Field(..., alias="ferry_operator")
    from_port: str = Field(..., alias="origin")
    to_port: str = Field(..., alias="destination")
    status: FerryStatus = Field(..., alias="departure_status")
    vessel_name: str
    boarding_time: Optional[str] = None
    boarding_close_time: Optional[str] = None
    scheduled_departure: Optional[str] = Field(None, alias="stb")
    scheduled_arrival: Optional[str] = Field(None, alias="atb")
    estimated_departure: Optional[str] = Field(None, alias="etb")
    estimated_arrival: Optional[str] = Field(None, alias="eta")
    
    @field_validator("trip_id")
    @classmethod
    def validate_trip_id(cls, v):
        """Validate trip ID format."""
        if not v or len(v.strip()) == 0:
            raise ValueError("Trip ID cannot be empty")
        return v.strip()
    
    @field_validator("operator")
    @classmethod
    def validate_operator(cls, v):
        """Validate operator name."""
        if not v or len(v.strip()) == 0:
            raise ValueError("Operator cannot be empty")
        return v.strip()
    
    @field_validator("vessel_name")
    @classmethod
    def validate_vessel_name(cls, v):
        """Validate vessel name."""
        if not v or len(v.strip()) == 0:
            raise ValueError("Vessel name cannot be empty")
        return v.strip()
    
    @field_validator("from_port", "to_port")
    @classmethod
    def validate_ports(cls, v):
        """Validate port codes."""
        if not v or len(v.strip()) == 0:
            raise ValueError("Port code cannot be empty")
        return v.strip()
    
    model_config = {
        "validate_by_name": True,
        "use_enum_values": True,
    } 