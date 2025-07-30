"""Scrapling - A lean, single-purpose HTML parser for ferry schedules."""

from .parser import parse_schedule_html
from .models import FerryRow, FerryDirection
from .diff import ScheduleDiff, diff_schedules, print_diff
from .scraper import FerryScheduleScraper
from .exporter import ExcelExporter
from .exceptions import UnknownDirectionError, ValidationError

__version__ = "0.1.0"
__all__ = [
    "parse_schedule_html",
    "FerryRow",
    "FerryDirection", 
    "ScheduleDiff",
    "diff_schedules",
    "print_diff",
    "FerryScheduleScraper",
    "ExcelExporter",
    "UnknownDirectionError",
    "ValidationError",
] 