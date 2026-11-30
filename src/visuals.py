"""Create PNG charts using Matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def create_charts(department_summary, monthly_attendance, output_dir):
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(7, 5))
    plt.pie(department_summary["total_salary_cost"],
            labels=department_summary["department"], autopct="%1.1f%%", startangle=90)
    plt.title("Department-wise Monthly Salary Cost")
    plt.tight_layout()
    plt.savefig(out/"department_salary_cost.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.plot(monthly_attendance["month"].dt.strftime("%b %Y"),
             monthly_attendance["average_attendance"], marker="o")
    plt.title("Average Attendance Trend")
    plt.xlabel("Month")
    plt.ylabel("Attendance (%)")
    plt.ylim(0, 100)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(out/"attendance_trend.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.bar(department_summary["department"], department_summary["average_salary"])
    plt.title("Average Salary by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Monthly Salary (₹)")
    plt.tight_layout()
    plt.savefig(out/"average_salary_department.png", dpi=150)
    plt.close()
