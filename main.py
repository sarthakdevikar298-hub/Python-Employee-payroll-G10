"""Employee Management & Payroll Analytics System - Group G10 / Project P9."""
from pathlib import Path
import pandas as pd
from src.cleaning import clean_employee_data, clean_attendance_data
from src.analysis import (build_payroll, department_analysis, attendance_analysis,
                          flag_attrition_risk, workforce_kpis)
from src.visuals import create_charts
from src.employee_manager import add_employee, edit_employee, delete_employee

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUTPUT = ROOT / "outputs"

def print_menu():
    print("\n=== EMPLOYEE MANAGEMENT & PAYROLL ANALYTICS ===")
    print("1. View employees")
    print("2. Add employee")
    print("3. Edit employee")
    print("4. Delete employee")
    print("5. Run payroll and analytics report")
    print("0. Exit")

def manage_records():
    employee_file = DATA / "employees.csv"
    while True:
        print_menu()
        choice = input("Enter choice: ").strip()
        try:
            if choice == "1":
                print(pd.read_csv(employee_file).to_string(index=False))
            elif choice == "2":
                record = {
                    "employee_id": input("Employee ID (EMP-1023): ").strip().upper(),
                    "name": input("Name: ").strip(),
                    "department": input("Department: ").strip().title(),
                    "monthly_salary": input("Monthly salary: ").strip(),
                    "pan": input("PAN (ABCDE1234F): ").strip().upper(),
                    "phone": input("10-digit phone: ").strip(),
                    "performance": input("Performance (1-5): ").strip(),
                    "joining_date": input("Joining date (YYYY-MM-DD): ").strip()
                }
                add_employee(employee_file, record)
                print("Employee added successfully.")
            elif choice == "3":
                emp_id = input("Employee ID: ").strip().upper()
                field = input("Field (name/department/monthly_salary/performance/phone): ").strip()
                value = input("New value: ").strip()
                edit_employee(employee_file, emp_id, field, value)
                print("Employee updated successfully.")
            elif choice == "4":
                delete_employee(employee_file, input("Employee ID: ").strip().upper())
                print("Employee deleted successfully.")
            elif choice == "5":
                run_analytics()
            elif choice == "0":
                print("Thank you.")
                break
            else:
                print("Invalid choice.")
        except Exception as exc:
            print("Operation could not be completed:", exc)

def run_analytics():
    employees = clean_employee_data(DATA/"employees.csv")
    attendance = clean_attendance_data(DATA/"attendance.csv")
    payroll = build_payroll(employees)
    dept = department_analysis(payroll)
    monthly, dept_attendance = attendance_analysis(attendance, employees)
    risk = flag_attrition_risk(employees, attendance)
    kpis = workforce_kpis(payroll, attendance)

    OUTPUT.mkdir(exist_ok=True)
    employees.to_csv(OUTPUT/"cleaned_employees.csv", index=False)
    attendance.to_csv(OUTPUT/"cleaned_attendance.csv", index=False)
    payroll.to_csv(OUTPUT/"payroll_report.csv", index=False)
    dept.to_csv(OUTPUT/"department_summary.csv", index=False)
    risk.to_csv(OUTPUT/"attrition_risk_report.csv", index=False)
    create_charts(dept, monthly, OUTPUT)

    print("\n--- WORKFORCE KPIs ---")
    for key, value in kpis.items():
        print(f"{key.replace('_', ' ').title()}: {value:,.2f}" if isinstance(value, float) else f"{key}: {value}")
    print("\n--- DEPARTMENT-WISE SALARY COST ---")
    print(dept.to_string(index=False))
    print("\n--- MONTHLY ATTENDANCE TREND ---")
    print(monthly.to_string(index=False))
    print("\n--- ATTRITION RISK FLAGS ---")
    print(risk.loc[risk["attrition_risk"],
          ["employee_id", "name", "department", "attendance_rate", "performance", "risk_reason"]].to_string(index=False))
    print("\nReports and 3 charts saved in the outputs/ folder.")

if __name__ == "__main__":
    print("Group: G10 | Project: P9 | Members: FM1113, FM1213")
    print("Choose option 5 for the complete analytics demo.")
    manage_records()
