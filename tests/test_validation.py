"""Tests for validation and models."""

import pytest
from datetime import date, time
from pydantic import ValidationError

from scrapling.models import FerryRow, FerryDirection, FerryStatus


class TestFerryRow:
    """Test cases for FerryRow model validation."""
    
    def test_valid_ferry_row(self):
        """Test creating a valid FerryRow."""
        data = {
            "direction": FerryDirection.DEPARTURE,
            "date": date(2025, 8, 5),
            "time": time(14, 40),
            "trip_code": "RWIN1430",
            "ferry_operator": "INDOFALCON PTE LTD",
            "origin": "HFPT",
            "destination": "MTSFT",
            "departure_status": "CONFIRMED",
            "vessel_name": "HERON SPIRIT",
        }
        
        row = FerryRow(**data)
        
        assert row.direction == FerryDirection.DEPARTURE
        assert row.date == date(2025, 8, 5)
        assert row.time == time(14, 40)
        assert row.trip_id == "RWIN1430"
        assert row.operator == "INDOFALCON PTE LTD"
        assert row.from_port == "HFPT"
        assert row.to_port == "MTSFT"
        assert row.status == FerryStatus.CONFIRMED
        assert row.vessel_name == "HERON SPIRIT"
    
    def test_empty_trip_id_validation(self):
        """Test validation fails with empty trip_id."""
        data = {
            "direction": FerryDirection.DEPARTURE,
            "date": date(2025, 8, 5),
            "time": time(14, 40),
            "trip_code": "",
            "ferry_operator": "OPERATOR",
            "origin": "PORT1",
            "destination": "PORT2",
            "departure_status": "CONFIRMED",
            "vessel_name": "VESSEL",
        }
        
        with pytest.raises(ValidationError, match="Trip ID cannot be empty"):
            FerryRow(**data)
    
    def test_empty_operator_validation(self):
        """Test validation fails with empty operator."""
        data = {
            "direction": FerryDirection.DEPARTURE,
            "date": date(2025, 8, 5),
            "time": time(14, 40),
            "trip_code": "TEST123",
            "ferry_operator": "",
            "origin": "PORT1",
            "destination": "PORT2",
            "departure_status": "CONFIRMED",
            "vessel_name": "VESSEL",
        }
        
        with pytest.raises(ValidationError, match="Operator cannot be empty"):
            FerryRow(**data)
    
    def test_empty_vessel_name_validation(self):
        """Test validation fails with empty vessel_name."""
        data = {
            "direction": FerryDirection.DEPARTURE,
            "date": date(2025, 8, 5),
            "time": time(14, 40),
            "trip_code": "TEST123",
            "ferry_operator": "OPERATOR",
            "origin": "PORT1",
            "destination": "PORT2",
            "departure_status": "CONFIRMED",
            "vessel_name": "",
        }
        
        with pytest.raises(ValidationError, match="Vessel name cannot be empty"):
            FerryRow(**data)
    
    def test_empty_port_validation(self):
        """Test validation fails with empty port codes."""
        data = {
            "direction": FerryDirection.DEPARTURE,
            "date": date(2025, 8, 5),
            "time": time(14, 40),
            "trip_code": "TEST123",
            "ferry_operator": "OPERATOR",
            "origin": "",
            "destination": "PORT2",
            "departure_status": "CONFIRMED",
            "vessel_name": "VESSEL",
        }
        
        with pytest.raises(ValidationError, match="Port code cannot be empty"):
            FerryRow(**data)
    
    def test_whitespace_trimming(self):
        """Test that whitespace is trimmed from text fields."""
        data = {
            "direction": FerryDirection.DEPARTURE,
            "date": date(2025, 8, 5),
            "time": time(14, 40),
            "trip_code": "  TEST123  ",
            "ferry_operator": "  OPERATOR  ",
            "origin": "  PORT1  ",
            "destination": "  PORT2  ",
            "departure_status": "CONFIRMED",
            "vessel_name": "  VESSEL  ",
        }
        
        row = FerryRow(**data)
        
        assert row.trip_id == "TEST123"
        assert row.operator == "OPERATOR"
        assert row.from_port == "PORT1"
        assert row.to_port == "PORT2"
        assert row.vessel_name == "VESSEL"
    
    def test_optional_fields(self):
        """Test that optional fields can be None."""
        data = {
            "direction": FerryDirection.DEPARTURE,
            "date": date(2025, 8, 5),
            "time": time(14, 40),
            "trip_code": "TEST123",
            "ferry_operator": "OPERATOR",
            "origin": "PORT1",
            "destination": "PORT2",
            "departure_status": "CONFIRMED",
            "vessel_name": "VESSEL",
            "boarding_time": None,
            "boarding_close_time": None,
            "stb": None,
            "atb": None,
            "etb": None,
            "eta": None,
        }
        
        row = FerryRow(**data)
        
        assert row.boarding_time is None
        assert row.boarding_close_time is None
        assert row.scheduled_departure is None
        assert row.scheduled_arrival is None
        assert row.estimated_departure is None
        assert row.estimated_arrival is None


class TestFerryDirection:
    """Test cases for FerryDirection enum."""
    
    def test_departure_value(self):
        """Test DEPARTURE enum value."""
        assert FerryDirection.DEPARTURE == "departure"
    
    def test_arrival_value(self):
        """Test ARRIVAL enum value."""
        assert FerryDirection.ARRIVAL == "arrival"


class TestFerryStatus:
    """Test cases for FerryStatus enum."""
    
    def test_confirmed_value(self):
        """Test CONFIRMED enum value."""
        assert FerryStatus.CONFIRMED == "CONFIRMED"
    
    def test_cancelled_value(self):
        """Test CANCELLED enum value."""
        assert FerryStatus.CANCELLED == "CANCELLED"
    
    def test_arrived_value(self):
        """Test ARRIVED enum value."""
        assert FerryStatus.ARRIVED == "ARRIVED" 