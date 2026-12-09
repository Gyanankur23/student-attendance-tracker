from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = ["student_id", "student_name", "subject", "classes_held", "classes_attended", "assessment_score", "maximum_score"]


def read_attendance_file(path):
    dataframe = pd.read_excel(path) if Path(path).suffix.lower() in {".xlsx", ".xls"} else pd.read_csv(path)
    dataframe.columns = [column.strip().lower().replace(" ", "_") for column in dataframe.columns]
    return dataframe


def clean_attendance(df):
    result = df.copy()
    result.columns = [column.strip().lower().replace(" ", "_") for column in result.columns]
    result.columns = result.columns.str.replace(r"(?<=[a-z])(?=[A-Z])", "_", regex=True).str.lower()
    missing = set(REQUIRED_COLUMNS) - set(result.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    numeric_columns = ["classes_held", "classes_attended", "assessment_score", "maximum_score"]
    for column in numeric_columns:
        result[column] = pd.to_numeric(result[column], errors="coerce")
    result = result.dropna(subset=["student_id", "student_name", "subject"])
    result = result[(result["classes_held"] > 0) & (result["classes_attended"] >= 0) & (result["classes_attended"] <= result["classes_held"]) & (result["maximum_score"] > 0)]
    result["attendance_percentage"] = (result["classes_attended"] / result["classes_held"] * 100).round(2)
    result["assessment_percentage"] = (result["assessment_score"] / result["maximum_score"] * 100).round(2)
    result["below_minimum_attendance"] = result["attendance_percentage"] < 75
    return result.drop_duplicates(subset=["student_id", "subject"], keep="last")


def summarize_by_subject(df):
    return df.groupby("subject", as_index=False).agg(
        students=("student_id", "nunique"),
        average_attendance=("attendance_percentage", "mean"),
        average_assessment=("assessment_percentage", "mean"),
        flagged_students=("below_minimum_attendance", "sum"),
    ).round(2)


def export_summary(cleaned, output_path, minimum_attendance=75):
    summary = summarize_by_subject(cleaned)
    flagged = cleaned[cleaned["attendance_percentage"] < minimum_attendance]
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Subject Summary", index=False)
        flagged.to_excel(writer, sheet_name="Attendance Flags", index=False)
    return summary, flagged
