"""Pandas and NumPy workforce analysis."""
import numpy as np
import pandas as pd
from .payroll import calculate_payroll, payroll_array

def build_payroll(employees):
    df = employees.copy()
    payroll_rows = df["monthly_salary"].apply(calculate_payroll).apply(pd.Series)
    return pd.concat([df.reset_index(drop=True), payroll_rows], axis=1)

def department_analysis(payroll):
    summary = payroll.groupby("department").agg(
        employee_count=("employee_id", "count"),
        total_salary_cost=("gross_salary", "sum"),
        average_salary=("gross_salary", "mean"),
        total_net_pay=("net_salary", "sum")
    ).round(2).reset_index()
    return summary

def attendance_analysis(attendance, employees):
    merged = attendance.merge(employees[["employee_id", "department"]], on="employee_id", how="left")
    monthly = merged.groupby("month").agg(
        average_attendance=("attendance_rate", "mean"),
        total_present_days=("present_days", "sum")
    ).round(2).reset_index()
    department = merged.groupby("department").agg(
        average_attendance=("attendance_rate", "mean")
    ).round(2).reset_index()
    return monthly, department

def flag_attrition_risk(employees, attendance):
    latest = attendance.sort_values("month").groupby("employee_id").tail(1)
    result = employees.merge(latest[["employee_id", "attendance_rate"]], on="employee_id", how="left")
    result["risk_reason"] = result.apply(
        lambda r: "Low attendance and performance"
        if r["attendance_rate"] < 75 and r["performance"] < 3.5
        else ("Low attendance" if r["attendance_rate"] < 75
        else ("Low performance" if r["performance"] < 3.0 else "No immediate flag")),
        axis=1
    )
    result["attrition_risk"] = result["risk_reason"] != "No immediate flag"
    return result

def workforce_kpis(payroll, attendance):
    employee_records = payroll.to_dict("records")  # list of dictionaries
    salary_values = [record["gross_salary"] for record in employee_records]  # list
    department_names = set(payroll["department"].tolist())  # unique departments
    stats = payroll_array(salary_values)
    stats["employees"] = int(len(employee_records))
    stats["unique_departments"] = len(department_names)
    stats["average_attendance"] = round(float(np.mean(attendance["attendance_rate"])), 2) if len(attendance) else 0
    stats["total_monthly_net_pay"] = round(float(payroll["net_salary"].sum()), 2)
    return stats
