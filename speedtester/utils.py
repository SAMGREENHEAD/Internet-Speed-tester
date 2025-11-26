"""Utility helpers for speed test"""

def bits_to_mbps(bps: float) -> float:
    """Convert bits per second to Megabits per second, rounded to 2 decimals."""
    return round(bps / 1_000_000, 2)
