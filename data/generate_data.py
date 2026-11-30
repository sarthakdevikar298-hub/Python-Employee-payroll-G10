"""Generate realistic synthetic employee and monthly attendance data.
Run: python data/generate_data.py
"""
import csv
import random
from pathlib import Path

random.seed(10)
ROOT = Path(__file__).resolve().parent
departments = ["IT", "HR", "Finance", "Sales", "Operations"]
names = ["Aarav", "Diya", "Ishaan", "Meera", "Kabir", "Anaya", "Rohan", "Ira",
         "Vivaan", "Sara", "Aditya", "Kiara", "Arjun", "Mira", "Reyansh",
         "Tara", "Dev", "Aanya", "Neil", "Myra", "Kunal", "Riya", "Om",
         "Sana", "Yash", "Nisha", "Rahul", "Pooja", "Amit", "Sneha"]
months = ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06"]

employees = []
for i, name in enumerate(names, start=1):
    salary = random.randrange(22000, 95001, 1000)
    employees.append({
        "employee_id": f"EMP-{1000+i}",
        "name": name,
        "department": random.choice(departments),
        "monthly_salary": salary,
        "pan": f"ABCDE{1000+i:04d}F",
        "phone": f"98{random.randint(10000000,99999999)}",
        "performance": round(random.uniform(2.5, 5.0), 1),
        "joining_date": f"202{random.randint(0,5)}-{random.randint(1,12):02d}-15"
    })

# Add deliberately messy salary strings and one duplicate record.
for row in employees:
    row["monthly_salary"] = f"Rs. {row['monthly_salary']:,}"
employees.append(employees[0].copy())

with (ROOT/"employees.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=employees[0].keys())
    w.writeheader()
    w.writerows(employees)

attendance = []
for emp in employees[:-1]:
    for month in months:
        working = 26
        present = random.randint(16, 26)
        attendance.append({
            "employee_id": emp["employee_id"],
            "month": month,
            "present_days": f"{present} days" if random.random() < 0.2 else present,
            "working_days": working
        })
# One duplicate and one deliberately invalid row to demonstrate cleaning.
attendance.append(attendance[0].copy())
attendance.append({"employee_id": "BAD-ID", "month": "2026-06",
                   "present_days": "unknown", "working_days": 26})

with (ROOT/"attendance.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=attendance[0].keys())
    w.writeheader()
    w.writerows(attendance)

print(f"Generated {len(employees)} employee rows and {len(attendance)} attendance rows.")
