import csv
class Employee:
    def __init__(self, row):
        self.employee_id = row["employee_id"]
        self.name = row["name"]
        self.dept = row["dept"]
        self.rate = float(row["rate"])
        self.status = row["status"]

        if self.status not in ("Full-time", "Part-time"):
            raise ValueError("Invalid employment status")
        if self.rate <= 0:
            raise ValueError("Invalid pay rate")

def enter_hours(prompt, maximum):
    while True:
        try:
            hours = float(input(prompt))
            if 0 <= hours <= maximum:
                return hours
            print(f"Enter hours between 0 and {maximum}.")
        except ValueError:
            print("Please enter a valid number.")

def holiday_pay(employee, hours):
    rate = employee.rate
    if employee.status == "Full-time":
        if hours == 0:
            return 8 * rate
        overtime = enter_hours("Overtime hours included:", hours)
        regular = hours - overtime
        return regular * rate * 2 + overtime * rate * 2.5
    
    else:
    
        if hours == 0:
            return 4 * rate
        return hours * rate * 1.5

def write_report(results, total):
    with open("holiday_report.txt", "w") as report:
        report.write("Food and Beverage Holiday Payroll\n\n")
        for line in results:
            report.write(line + "\n")
        report.write(f"\nTotal holiday pay: ${total:.2f}\n")

def main():
    results = []
    total = 0
    print("Food and Beverage Holiday Payroll")
    with open ("employees.csv", "r") as file:
        for row in csv.DictReader(file):
            try:
                employee = Employee(row)
            except ValueError as error:
                print(row["name"], error)
                return

            print(employee.employee_id, employee.name)
            print(employee.dept, employee.status)
            print(f"Hourly rate: ${employee.rate:.2f}")

            hours = enter_hours("Enter holiday hours worked: ", 24)
            pay = holiday_pay(employee, hours)
            total += pay
            results.append(
                 f"{employee.employee_id} | {employee.name} | "
                 f"{employee.dept} | {employee.status} | "
                 f"Hours: {hours} | Holiday Pay: ${pay:.2f}"
                    )

            print(f"Holiday Pay: ${pay:.2f}")
            print()

    write_report(results, total)
    print(f"Total holiday pay: ${total:.2f}")
    print("Holiday payroll report saved successfully.")

if __name__ == "__main__":
    main()10
