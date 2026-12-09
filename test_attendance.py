import pandas as pd

from attendance import clean_attendance, summarize_by_subject


def sample_data():
    return pd.DataFrame([
        {"Student ID": "S1", "Student Name": "Asha", "Subject": "Mathematics", "Classes Held": 20, "Classes Attended": 18, "Assessment Score": 45, "Maximum Score": 50},
        {"Student ID": "S2", "Student Name": "Ravi", "Subject": "Mathematics", "Classes Held": 20, "Classes Attended": 10, "Assessment Score": 30, "Maximum Score": 50},
        {"Student ID": "S1", "Student Name": "Asha", "Subject": "Physics", "Classes Held": 15, "Classes Attended": 14, "Assessment Score": 40, "Maximum Score": 50},
    ])


def test_percentages_and_flags():
    cleaned = clean_attendance(sample_data())
    assert cleaned.loc[cleaned["student_id"] == "S2", "below_minimum_attendance"].iloc[0]
    assert cleaned.loc[cleaned["student_id"] == "S1", "attendance_percentage"].max() == 93.33


def test_subject_summary():
    summary = summarize_by_subject(clean_attendance(sample_data()))
    mathematics = summary[summary["subject"] == "Mathematics"].iloc[0]
    assert mathematics["students"] == 2
    assert mathematics["flagged_students"] == 1
