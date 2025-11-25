"""Storage module for saving results to CSV and JSON."""

import csv
import json
from typing import List, Dict
from pathlib import Path


def save_to_csv(path: str, rows: List[Dict]):
    """
    Save results to a CSV file. Appends if file exists.
    
    Args:
        path: CSV file path
        rows: List of result dictionaries
    """
    if not rows:
        return

    path_obj = Path(path)
    file_exists = path_obj.exists()
    fieldnames = rows[0].keys()

    # Open in append mode
    with open(path_obj, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        # Write header only if file does not exist
        if not file_exists:
            writer.writeheader()

        writer.writerows(rows)


def save_to_json(path: str, rows: List[Dict]):
    """
    Save results as JSON lines (one JSON object per line).
    
    Args:
        path: JSON file path
        rows: List of result dictionaries
    """
    if not rows:
        return

    path_obj = Path(path)
    with open(path_obj, mode="a", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
