"""Simple CSV-backed employee record management."""
import pandas as pd
from pathlib import Path
from .cleaning import EMP_ID_RE, PAN_RE, PHONE_RE, clean_salary

def add_employee(path, record):
    if not EMP_ID_RE.fullmatch(record["employee_id"]):
        raise ValueError("Employee ID must look like EMP-1023")
    if not PAN_RE.fullmatch(record["pan"]):
        raise ValueError("PAN must look like ABCDE1234F")
    if not PHONE_RE.fullmatch(record["phone"]):
        raise ValueError("Phone must be a valid 10-digit Indian mobile number")
    df = pd.read_csv(path, dtype=str)
    if record["employee_id"] in df["employee_id"].values:
        raise ValueError("Employee ID already exists")
    record["monthly_salary"] = clean_salary(record["monthly_salary"])
    pd.concat([df, pd.DataFrame([record])], ignore_index=True).to_csv(path, index=False)

def edit_employee(path, employee_id, field, value):
    allowed = {"name", "department", "monthly_salary", "performance", "phone"}
    if field not in allowed:
        raise ValueError(f"Editable fields: {', '.join(sorted(allowed))}")
    df = pd.read_csv(path, dtype=str)
    if employee_id not in df["employee_id"].values:
        raise ValueError("Employee not found")
    if field == "monthly_salary":
        value = clean_salary(value)
    df.loc[df["employee_id"] == employee_id, field] = value
    df.to_csv(path, index=False)

def delete_employee(path, employee_id):
    df = pd.read_csv(path, dtype=str)
    before = len(df)
    df = df[df["employee_id"] != employee_id]
    if len(df) == before:
        raise ValueError("Employee not found")
    df.to_csv(path, index=False)
