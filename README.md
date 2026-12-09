# Student Attendance and Performance Data Tracker

This Python project processes semester attendance and assessment spreadsheets, calculates subject-wise percentages, flags students below the attendance threshold, and exports review-ready Excel reports.

**Project completion:** March 2026

## Features

- Accepts CSV or Excel input
- Normalizes inconsistent column names
- Validates attendance and assessment values
- Calculates attendance and assessment percentages
- Flags records below a configurable attendance threshold
- Produces subject-level summary and attendance-flag worksheets

## Requirements

Python 3.11 or newer is recommended.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

```powershell
python main.py semester_attendance.xlsx --output reports\attendance_summary.xlsx --minimum-attendance 75
```

Expected fields include student ID, student name, subject, classes held, classes attended, assessment score, and maximum score.

## Tests

```powershell
pytest
```

## Project structure

- `attendance.py`: cleaning, calculations, and Excel export
- `main.py`: command-line interface
- `test_attendance.py`: percentage and summary tests
