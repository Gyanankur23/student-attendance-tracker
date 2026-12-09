import argparse
from pathlib import Path

import pandas as pd

from attendance import clean_attendance, export_summary, read_attendance_file


def main():
    parser = argparse.ArgumentParser(description="Process semester attendance and assessment data.")
    parser.add_argument("input", type=Path, help="CSV or Excel attendance file")
    parser.add_argument("--output", type=Path, default=Path("attendance_summary.xlsx"))
    parser.add_argument("--minimum-attendance", type=float, default=75)
    args = parser.parse_args()

    raw = read_attendance_file(args.input)
    cleaned = clean_attendance(raw)
    summary, flagged = export_summary(cleaned, args.output, args.minimum_attendance)
    print(f"Processed {len(cleaned)} records; flagged {len(flagged)} below-threshold records.")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
