import csv
from tabulate import tabulate
def main()
    employees = load_employees("employees.csv")
    payroll_summary =[]
    
    for emp in employees:
        hours = get_hours_worked(emp[""name"], emp[""dept"])
        holiday_pay = calculate_holiday_pay(emp["rate"], emp["status", hours])
        
