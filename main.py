#!/usr/bin/env python3
"""Write a 3 AM trading-bot status line to entry.txt."""
import os
from pathlib import Path

MAX_CHARS = 139
TIME_STAMP = "3:26 AM"
POSITION = "Still in the trade, -6.2%."
RISK_NOTE = "Stop-loss says hi,"
EXIT_NOTE = "take-profit ghosted us,"
MOOD = "and I'm running on spite"
BATTERY = "and 4% battery."

def join_parts(parts):
    cleaned = [" ".join(part.split()) for part in parts if part.strip()]
    return " ".join(cleaned)

def build_status():
    opening = f"{TIME_STAMP}: {POSITION}"
    middle = join_parts([RISK_NOTE, EXIT_NOTE])
    ending = join_parts([MOOD, BATTERY])
    return join_parts([opening, middle, ending])

def write_entry(text, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target

def main():
    status = build_status()
    assert 0 < len(status) <= MAX_CHARS, len(status)
    assert "\n" not in status and status == status.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(status, output_dir)

if __name__ == "__main__":
    main()
