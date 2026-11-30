"""Regex validation and cleaning functions."""
import re
import pandas as pd

EMP_ID_RE = re.compile(r"^EMP-\d{4}$")
PAN_RE = re.compile(r"^[A-Z]{5}\d{4}[A-Z]$")
PHONE_RE = re.compile(r"^[6-9]\d{9}$")

def clean_salary(value):
    """Convert salary text such as 'Rs. 45,000' or '₹45000' to a number."""
    digits = re.sub(r"[^\d]", "", str(value))
    return float(digits) if digits else None

def clean_number(value):
    digits = re.sub(r"\D", "", str(value))
    return int(digits) if digits else None

def clean_employee_data(path):
    df = pd.read_csv(path, dtype=str)
    df["employee_id"] = df["employee_id"].str.strip().str.upper()
    df["pan"] = df["pan"].str.strip().str.upper()
    df["phone"] = df["phone"].str.strip()
    df["monthly_salary"] = df["monthly_salary"].apply(clean_salary)
    df["performance"] = pd.to_numeric(df["performance"], errors="coerce")
    df["joining_date"] = pd.to_datetime(df["joining_date"], errors="coerce")
    df["employee_id_valid"] = df["employee_id"].apply(lambda x: bool(EMP_ID_RE.fullmatch(str(x))))
    df["pan_valid"] = df["pan"].apply(lambda x: bool(PAN_RE.fullmatch(str(x))))
    df["phone_valid"] = df["phone"].apply(lambda x: bool(PHONE_RE.fullmatch(str(x))))
    df = df.drop_duplicates(subset=["employee_id"], keep="first")
    df = df.dropna(subset=["employee_id", "monthly_salary", "performance"])
    df = df[df["employee_id_valid"] & df["pan_valid"] & df["phone_valid"]]
    return df.drop(columns=["employee_id_valid", "pan_valid", "phone_valid"])

def clean_attendance_data(path):
    df = pd.read_csv(path, dtype=str)
    df["employee_id"] = df["employee_id"].str.strip().str.upper()
    df["present_days"] = df["present_days"].apply(clean_number)
    df["working_days"] = df["working_days"].apply(clean_number)
    df["month"] = pd.to_datetime(df["month"], format="%Y-%m", errors="coerce")
    df = df.dropna(subset=["employee_id", "present_days", "working_days", "month"])
    df = df[df["employee_id"].apply(lambda x: bool(EMP_ID_RE.fullmatch(str(x))))]
    df = df[df["working_days"] > 0]
    df = df.drop_duplicates(subset=["employee_id", "month"], keep="first")
    df["attendance_rate"] = (df["present_days"] / df["working_days"] * 100).round(2)
    return df
