# cli_demo_python.py
# ============================================================
# FALLBACK for Demo 06 if gh copilot CLI is not installed
# Shows CLI-style automation using Python subprocess
# ============================================================
# TRAINER: Use this if `gh copilot` isn't set up.
# Run: python cli_demo_python.py
# It simulates the DevOps automation scenario end-to-end.
# ============================================================

# TRAINER NOTE: Open this file and use Copilot to complete the
# function bodies. Use this Chat prompt:
#
#   "Act as a DevOps automation engineer.
#    Complete each of these Python functions.
#    Use subprocess, pathlib, and datetime.
#    Each function should have proper error handling and logging."

import logging
import os
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

logger = logging.getLogger(__name__)


def find_recently_modified_files(directory: str, days: int = 7, extension: str = ".py") -> list[Path]:
    """Find all files with given extension modified within the last N days.

    Args:
        directory: Root directory to search.
        days: Number of days to look back.
        extension: File extension to filter (e.g., '.py', '.log').

    Returns:
        List of Path objects for matching files.
    """
    # ← Copilot will complete this using pathlib and datetime
    pass


def get_disk_usage_sorted(directory: str) -> list[tuple[str, int]]:
    """Get disk usage of immediate subdirectories, sorted largest first.

    Args:
        directory: Parent directory to analyse.

    Returns:
        List of (path, size_bytes) tuples sorted by size descending.
    """
    # ← Copilot will generate du-style logic using os.scandir
    pass


def grep_recent_errors(log_directory: str, hours: int = 2) -> dict[str, int]:
    """Scan log files for ERROR lines in the last N hours.

    Args:
        log_directory: Directory containing .log files.
        hours: How many hours back to search.

    Returns:
        Dict mapping error message → occurrence count, sorted by count.
    """
    # ← Copilot will generate file scanning + regex matching
    pass


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    print("\n=== DevOps Automation Demo ===\n")

    # Demo 1: Recently modified Python files
    print("1. Recently modified Python files (last 7 days):")
    files = find_recently_modified_files(".", days=7, extension=".py")
    if files:
        for f in files[:5]:
            print(f"   {f}")
    else:
        print("   (No files found or function not yet implemented)")

    # Demo 2: Disk usage
    print("\n2. Subdirectory disk usage (sorted):")
    usage = get_disk_usage_sorted(".")
    for path, size in (usage or [])[:5]:
        print(f"   {size:>12,} bytes  {path}")

    print("\n=== Demo Complete ===")
