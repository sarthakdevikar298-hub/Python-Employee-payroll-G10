# Employee Management & Payroll Analytics System
**Group:** G10  
**Project:** P9  
**Members:** FM1113 and FM1213

## 1. Problem statement
HR teams need to maintain employee information, calculate payroll consistently, and understand workforce costs and attendance. This Python application provides CSV-backed employee record management, payroll calculation, department analysis, attendance reporting and rule-based attrition-risk flags.

## 2. Features
- View, add, edit and delete employee records.
- Validate employee IDs (`EMP-1023`), PAN (`ABCDE1234F`) and 10-digit Indian mobile numbers using regular expressions.
- Clean salary text such as `Rs. 45,000` and attendance text such as `22 days`.
- Calculate gross salary, PF, professional tax, illustrative monthly TDS and net salary.
- Analyze department-wise salary cost and average salary with Pandas `groupby`.
- Analyze monthly and department-wise attendance.
- Flag possible attrition risk using attendance and performance thresholds.
- Use NumPy for payroll totals, average, median and attendance calculations.
- Generate three Matplotlib charts and CSV reports.

## 3. Dataset
The project uses synthetic data generated locally by `data/generate_data.py`.
- `employees.csv`: employee ID, name, department, monthly salary, PAN, phone, performance and joining date.
- `attendance.csv`: employee ID, month, present days and working days.
- The generator deliberately includes a duplicate, currency symbols/commas, mixed text formats and an invalid row so the cleaning module has real work to do.
- No real employee or personal data is used.

## 4. Payroll assumptions
These are **illustrative academic assumptions only**, not official tax advice or current Indian tax rules:
- Basic salary = 60% of monthly gross salary.
- Employee PF deduction = 12% of basic salary.
- Professional tax = ₹200 per month when gross salary exceeds ₹10,000.
- Annual income tax is estimated using the progressive slabs coded in `src/payroll.py`, then divided by 12 for monthly TDS.
- Net salary = gross salary − PF − professional tax − monthly TDS.
Explain these assumptions during the presentation. They can be changed in `src/payroll.py` if your teacher gives different slabs.

## 5. Attrition-risk rule
The application flags an employee if latest attendance is below 75% or performance is below 3.0/5. A flag is only a simple project indicator, not a prediction or an HR decision.

## 6. Project structure
```text
python-employee-payroll-G10/
├── data/
│   ├── employees.csv
│   ├── attendance.csv
│   └── generate_data.py
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   ├── payroll.py
│   ├── analysis.py
│   ├── visuals.py
│   └── employee_manager.py
├── outputs/
├── screenshots/
├── main.py
├── requirements.txt
└── README.md
```

## 7. How to run (Windows / VS Code)
1. Install Python 3.
2. Open this folder in VS Code.
3. Open Terminal in VS Code.
4. Install packages:
   ```bash
   python -m pip install -r requirements.txt
   ```
5. Generate the sample data (optional; sample CSV files are already included):
   ```bash
   python data/generate_data.py
   ```
6. Run:
   ```bash
   python main.py
   ```
7. Choose option `5` to run the complete payroll and analytics report. Options 1–4 demonstrate employee CRUD operations.

## 8. Outputs
After choosing option 5, these are created in `outputs/`:
- `cleaned_employees.csv`
- `cleaned_attendance.csv`
- `payroll_report.csv`
- `department_summary.csv`
- `attrition_risk_report.csv`
- `department_salary_cost.png`
- `attendance_trend.png`
- `average_salary_department.png`

## 9. Concepts demonstrated
- Data structures: lists of employee dictionaries, tuples for tax slabs, sets for unique department names, and dictionaries for payroll results; custom functions and modules.
- Regular expressions: employee ID, PAN, phone validation and salary/attendance text cleaning.
- Pandas: data cleaning, duplicate removal, merge, `groupby` and summary reports.
- NumPy: sum, mean and median calculations.
- Matplotlib: pie chart, line chart and bar chart.
- `datetime`: date parsing and monthly attendance reporting.

## 10. Suggested resume bullet
Developed a Python-based employee management and payroll analytics system for synthetic HR records, implementing regex-based validation, automated payroll calculations, Pandas department/attendance analysis, NumPy workforce metrics and three Matplotlib visualizations.

## 11. Group work split
- **Member FM1113:** dataset generation, regex validation/cleaning, employee record management and explanation of CRUD.
- **Member FM1213:** payroll calculations, NumPy/Pandas analytics and visualizations.
- **Both members:** testing, README, GitHub commits, slides and live demonstration.
Each member should make at least three meaningful commits from their own GitHub account, as required in the assignment.
