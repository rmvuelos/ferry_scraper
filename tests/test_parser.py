"""Tests for the parser module."""

import pytest
from datetime import date, time
from scrapling.parser import parse_schedule_html
from scrapling.models import FerryDirection, FerryStatus
from scrapling.exceptions import UnknownDirectionError, ParsingError, ValidationError


class TestParser:
    """Test cases for the main parser function."""
    
    def test_parse_valid_html(self):
        """Test parsing valid HTML with JSON data."""
        html = '''
        <html>
        <head><title>Ferry Departures</title></head>
        <body>
        <p style="display: none;">[{"trip_code":"RWIN1430","origin":"HFPT","destination":"MTSFT","departure_status":"CONFIRMED","arrival_status":"CONFIRMED","checkin_status":"CONFIRMED","pre_imm_status":"CONFIRMED","boarding_status":"CONFIRMED","boarding_time":"14:10","boarding_close_time":"14:15","pre_imm_time":"","pontoon_status":"CONFIRMED","trip_date":"20250805","stb":"14:40","stu":"14:30","atb":"","atu":"","etb":"14:40","etu":"14:30","vessel_name":"HERON SPIRIT","ferry_operator":"INDOFALCON PTE LTD","checked_in":2,"total_checked_in":2,"pre_imm":0,"total_pre_imm":2,"boarding":0,"total_boarding":0,"pontoon":0,"total_pontoon":0}]</p>
        </body>
        </html>
        '''
        
        rows = parse_schedule_html(html)
        
        assert len(rows) == 1
        row = rows[0]
        assert row.direction == FerryDirection.DEPARTURE
        assert row.date == date(2025, 8, 5)
        assert row.time == time(14, 40)
        assert row.trip_id == "RWIN1430"
        assert row.operator == "INDOFALCON PTE LTD"
        assert row.from_port == "HFPT"
        assert row.to_port == "MTSFT"
        assert row.status == FerryStatus.CONFIRMED
        assert row.vessel_name == "HERON SPIRIT"
    
    def test_parse_with_explicit_direction(self):
        """Test parsing with explicit direction parameter."""
        html = '''
        <html>
        <body>
        <p style="display: none;">[{"trip_code":"TEST123","origin":"PORT1","destination":"PORT2","departure_status":"CONFIRMED","trip_date":"20250805","stb":"10:30","vessel_name":"TEST VESSEL","ferry_operator":"TEST OPERATOR"}]</p>
        </body>
        </html>
        '''
        
        rows = parse_schedule_html(html, direction=FerryDirection.ARRIVAL)
        
        assert len(rows) == 1
        assert rows[0].direction == FerryDirection.ARRIVAL
    
    def test_parse_multiple_rows(self):
        """Test parsing multiple ferry rows."""
        html = '''
        <html>
        <body>
        <p style="display: none;">[
            {"trip_code":"TEST1","origin":"PORT1","destination":"PORT2","departure_status":"CONFIRMED","trip_date":"20250805","stb":"10:30","vessel_name":"VESSEL1","ferry_operator":"OPERATOR1"},
            {"trip_code":"TEST2","origin":"PORT2","destination":"PORT3","departure_status":"CANCELLED","trip_date":"20250805","stb":"11:30","vessel_name":"VESSEL2","ferry_operator":"OPERATOR2"}
        ]</p>
        </body>
        </html>
        '''
        
        rows = parse_schedule_html(html)
        
        assert len(rows) == 2
        assert rows[0].trip_id == "TEST1"
        assert rows[0].status == FerryStatus.CONFIRMED
        assert rows[1].trip_id == "TEST2"
        assert rows[1].status == FerryStatus.CANCELLED
    
    def test_parse_empty_html(self):
        """Test parsing empty HTML raises error."""
        with pytest.raises(ParsingError, match="Empty HTML content"):
            parse_schedule_html("")
    
    def test_parse_html_without_json(self):
        """Test parsing HTML without JSON data raises error."""
        html = "<html><body><p>No JSON here</p></body></html>"
        with pytest.raises(ParsingError, match="Could not find hidden paragraph"):
            parse_schedule_html(html)
    
    def test_parse_invalid_json(self):
        """Test parsing invalid JSON raises error."""
        html = '''
        <html>
        <body>
        <p style="display: none;">Invalid JSON</p>
        </body>
        </html>
        '''
        with pytest.raises(ParsingError, match="Failed to parse JSON"):
            parse_schedule_html(html)
    
    def test_parse_with_skip_errors(self):
        """Test parsing with skip_errors=True."""
        html = '''
        <html>
        <body>
        <p style="display: none;">[
            {"trip_code":"VALID","origin":"PORT1","destination":"PORT2","departure_status":"CONFIRMED","trip_date":"20250805","stb":"10:30","vessel_name":"VESSEL1","ferry_operator":"OPERATOR1"},
            {"trip_code":"","origin":"PORT1","destination":"PORT2","departure_status":"CONFIRMED","trip_date":"20250805","stb":"10:30","vessel_name":"VESSEL1","ferry_operator":"OPERATOR1"}
        ]</p>
        </body>
        </html>
        '''
        
        rows = parse_schedule_html(html, skip_errors=True)
        
        assert len(rows) == 1  # Only the valid row should be included
        assert rows[0].trip_id == "VALID"
    
    def test_parse_without_direction_inference(self):
        """Test parsing without direction inference."""
        html = '''
        <html>
        <body>
        <p style="display: none;">[{"trip_code":"TEST","origin":"PORT1","destination":"PORT2","departure_status":"CONFIRMED","trip_date":"20250805","stb":"10:30","vessel_name":"VESSEL","ferry_operator":"OPERATOR"}]</p>
        </body>
        </html>
        '''
        
        with pytest.raises(UnknownDirectionError):
            parse_schedule_html(html)
    
    def test_parse_with_direction_in_title(self):
        """Test direction inference from title."""
        html = '''
        <html>
        <head><title>Ferry Arrivals Schedule</title></head>
        <body>
        <p style="display: none;">[{"trip_code":"TEST","origin":"PORT1","destination":"PORT2","departure_status":"CONFIRMED","trip_date":"20250805","stb":"10:30","vessel_name":"VESSEL","ferry_operator":"OPERATOR"}]</p>
        </body>
        </html>
        '''
        
        rows = parse_schedule_html(html)
        assert rows[0].direction == FerryDirection.ARRIVAL
    
    def test_parse_with_direction_in_h1(self):
        """Test direction inference from h1 tag."""
        html = '''
        <html>
        <body>
        <h1>Today's Departures</h1>
        <p style="display: none;">[{"trip_code":"TEST","origin":"PORT1","destination":"PORT2","departure_status":"CONFIRMED","trip_date":"20250805","stb":"10:30","vessel_name":"VESSEL","ferry_operator":"OPERATOR"}]</p>
        </body>
        </html>
        '''
        
        rows = parse_schedule_html(html)
        assert rows[0].direction == FerryDirection.DEPARTURE 