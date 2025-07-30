"""Scrapling - A lean, single-purpose HTML parser for ferry schedules."""

from .parser import parse_schedule_html
from .models import FerryRow, FerryDirection, FerryStatus
from .diff import ScheduleDiff, diff_schedules, print_diff
from .exceptions import UnknownDirectionError, ValidationError

__version__ = "0.1.0"
__all__ = [
    "parse_schedule_html",
    "FerryRow",
    "FerryDirection", 
    "FerryStatus",
    "ScheduleDiff",
    "diff_schedules",
    "print_diff",
    "UnknownDirectionError",
    "ValidationError",
] 