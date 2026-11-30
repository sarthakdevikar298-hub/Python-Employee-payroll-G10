"""Payroll calculation. Tax slabs below are illustrative project assumptions,
not official tax advice or a statement of current Indian tax law.
"""
import numpy as np

def annual_income_tax(annual_salary):
    """Progressive illustrative tax calculation on annual gross salary."""
    slabs = [(300000, 0.00), (600000, 0.05), (900000, 0.10),
             (1200000, 0.15), (1500000, 0.20), (float("inf"), 0.30)]
    lower = 0
    tax = 0.0
    remaining = float(annual_salary)
    for upper, rate in slabs:
        taxable_in_slab = max(0, min(remaining, upper - lower))
        tax += taxable_in_slab * rate
        remaining -= taxable_in_slab
        lower = upper
        if remaining <= 0:
            break
    return tax

def calculate_payroll(monthly_salary):
    """Return gross, PF, professional tax, monthly TDS and net salary."""
    gross = float(monthly_salary)
    basic = gross * 0.60
    pf = basic * 0.12
    professional_tax = 200.0 if gross > 10000 else 0.0
    tds = annual_income_tax(gross * 12) / 12
    net = gross - pf - professional_tax - tds
    return {
        "gross_salary": round(gross, 2),
        "pf_deduction": round(pf, 2),
        "professional_tax": round(professional_tax, 2),
        "monthly_tds": round(tds, 2),
        "net_salary": round(net, 2)
    }

def payroll_array(salaries):
    """NumPy-based payroll totals for group-level calculations."""
    values = np.array(salaries, dtype=float)
    return {
        "total_gross": float(np.sum(values)),
        "average_gross": float(np.mean(values)) if values.size else 0.0,
        "median_gross": float(np.median(values)) if values.size else 0.0
    }
