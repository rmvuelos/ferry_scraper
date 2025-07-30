"""Module for comparing ferry schedules and detecting changes."""

from dataclasses import dataclass
from typing import List, Set, Dict, Any
from datetime import datetime

from .models import FerryRow, FerryStatus


@dataclass
class ScheduleDiff:
    """Represents differences between two ferry schedules."""
    
    new_rows: List[FerryRow]
    removed_rows: List[FerryRow]
    status_changes: List[Dict[str, Any]]
    total_old: int
    total_new: int
    
    def __post_init__(self):
        """Calculate summary statistics."""
        self.total_changes = len(self.new_rows) + len(self.removed_rows) + len(self.status_changes)
    
    def has_changes(self) -> bool:
        """Check if there are any changes."""
        return self.total_changes > 0
    
    def summary(self) -> str:
        """Get a human-readable summary of changes."""
        if not self.has_changes():
            return "No changes detected"
        
        parts = []
        if self.new_rows:
            parts.append(f"{len(self.new_rows)} new trips")
        if self.removed_rows:
            parts.append(f"{len(self.removed_rows)} removed trips")
        if self.status_changes:
            parts.append(f"{len(self.status_changes)} status changes")
        
        return f"Changes: {', '.join(parts)}"


def _create_row_key(row: FerryRow) -> str:
    """Create a unique key for a ferry row."""
    return f"{row.date}_{row.time}_{row.trip_id}_{row.direction}"


def _create_row_dict(rows: List[FerryRow]) -> Dict[str, FerryRow]:
    """Create a dictionary mapping row keys to FerryRow objects."""
    return {_create_row_key(row): row for row in rows}


def diff_schedules(old_rows: List[FerryRow], new_rows: List[FerryRow]) -> ScheduleDiff:
    """
    Compare two ferry schedules and return differences.
    
    Args:
        old_rows: Previous schedule rows
        new_rows: Current schedule rows
        
    Returns:
        ScheduleDiff object containing all differences
    """
    old_dict = _create_row_dict(old_rows)
    new_dict = _create_row_dict(new_rows)
    
    old_keys = set(old_dict.keys())
    new_keys = set(new_dict.keys())
    
    # Find new and removed rows
    added_keys = new_keys - old_keys
    removed_keys = old_keys - new_keys
    
    new_rows_list = [new_dict[key] for key in added_keys]
    removed_rows_list = [old_dict[key] for key in removed_keys]
    
    # Find status changes for existing rows
    common_keys = old_keys & new_keys
    status_changes = []
    
    for key in common_keys:
        old_row = old_dict[key]
        new_row = new_dict[key]
        
        if old_row.status != new_row.status:
            status_changes.append({
                "trip_id": old_row.trip_id,
                "date": old_row.date,
                "time": old_row.time,
                "direction": old_row.direction,
                "old_status": old_row.status,
                "new_status": new_row.status,
                "vessel_name": old_row.vessel_name,
            })
    
    return ScheduleDiff(
        new_rows=new_rows_list,
        removed_rows=removed_rows_list,
        status_changes=status_changes,
        total_old=len(old_rows),
        total_new=len(new_rows),
    )


def print_diff(diff: ScheduleDiff) -> None:
    """Pretty print the schedule differences."""
    print(f"Schedule Comparison Results")
    print(f"=" * 50)
    print(f"Total old rows: {diff.total_old}")
    print(f"Total new rows: {diff.total_new}")
    print(f"Total changes: {diff.total_changes}")
    print()
    
    if diff.new_rows:
        print("NEW TRIPS:")
        for row in diff.new_rows:
            print(f"  + {row.trip_id} | {row.date} {row.time} | {row.from_port} → {row.to_port} | {row.vessel_name}")
        print()
    
    if diff.removed_rows:
        print("REMOVED TRIPS:")
        for row in diff.removed_rows:
            print(f"  - {row.trip_id} | {row.date} {row.time} | {row.from_port} → {row.to_port} | {row.vessel_name}")
        print()
    
    if diff.status_changes:
        print("STATUS CHANGES:")
        for change in diff.status_changes:
            print(f"  ~ {change['trip_id']} | {change['date']} {change['time']} | "
                  f"{change['old_status']} → {change['new_status']} | {change['vessel_name']}")
        print()
    
    if not diff.has_changes():
        print("No changes detected.") 