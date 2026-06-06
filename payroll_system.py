import csv
import os
from datetime import date

EMPLOYEE_FILE = "employees.csv"
PAYSLIP_FILE = "payslips.csv"

PAYE_RATE = 0.20
PRSI_RATE = 0.04
USC_RATE = 0.03

EMPLOYER_NAME = "Banner Broadband Ltd"
EMPLOYER_NUMBER = "EMP001"


def initialise_payslip_file():
    """
    Creates the payslip file if it does not exist.
    """
    if not os.path.exists(PAYSLIP_FILE):
        with open(PAYSLIP_FILE, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(
                [
                    "employee_id",
                    "name",
                    "pps_number",
                    "prsi_class",
                    "hours_worked",
                    "gross_pay",
                    "paye",
                    "prsi",
                    "usc",
                    "total_deductions",
                    "net_pay",
                    "payment_date",
                ]
            )


def load_employees():
    """
    Loads employee records from employees.csv.
    """
    employees = []

    with open(EMPLOYEE_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            employees.append(row)

    return employees


def find_employee(employee_id):
    """
    Finds and returns an employee record by ID.
    """
    employees = load_employees()

    for employee in employees:
        if employee["employee_id"] == employee_id:
            return employee

    return None


def view_employee_list():
    """
    Displays all employees.
    """
    employees = load_employees()

    print(f"\nLoaded {len(employees)} employees.\n")

    print("===== EMPLOYEE LIST =====")

    for employee in employees:
        print(
            f"{employee['employee_id']} - "
            f"{employee['name']} ({employee['department']})"
        )

    print()


def calculate_payroll(hourly_rate, hours_worked):
    """
    Calculates gross pay, deductions and net pay.
    """
    if hours_worked > 40:
        regular_hours = 40
        overtime_hours = hours_worked - 40
    else:
        regular_hours = hours_worked
        overtime_hours = 0

    regular_pay = regular_hours * hourly_rate
    overtime_pay = overtime_hours * hourly_rate * 1.5

    gross_pay = regular_pay + overtime_pay

    paye = gross_pay * PAYE_RATE
    prsi = gross_pay * PRSI_RATE
    usc = gross_pay * USC_RATE

    total_deductions = paye + prsi + usc
    net_pay = gross_pay - total_deductions

    return (gross_pay, paye, prsi, usc, total_deductions, net_pay)


def generate_payslip():
    """
    Generates and stores a payslip.
    """
    employee_id = input("Enter employee ID: ")

    employee = find_employee(employee_id)

    if employee is None:
        print("Employee record not found.\n")
        return

    while True:
        try:
            hours_worked = float(input("Enter hours worked: "))

            if hours_worked < 0:
                print("Error: Hours worked cannot be negative. Please try again.\n")
            elif hours_worked > 80:
                print("Error: Hours exceed maximum allowed (80). Please try again.\n")
            else:
                break

        except ValueError:
            print("Error: Please enter a valid number.\n")

    payroll = calculate_payroll(float(employee["hourly_rate"]), hours_worked)

    with open(PAYSLIP_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(
            [
                employee["employee_id"],
                employee["name"],
                employee["pps_number"],
                employee["prsi_class"],
                hours_worked,
                f"{payroll[0]:.2f}",
                f"{payroll[1]:.2f}",
                f"{payroll[2]:.2f}",
                f"{payroll[3]:.2f}",
                f"{payroll[4]:.2f}",
                f"{payroll[5]:.2f}",
                str(date.today()),
            ]
        )

    print("Payslip generated successfully.\n")


def get_latest_payslip(employee_id):
    """
    Returns the most recent payslip for an employee.
    """
    latest_payslip = None

    with open(PAYSLIP_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["employee_id"] == employee_id:
                latest_payslip = row

    return latest_payslip


def display_payslip():
    """
    Displays an employee's most recent payslip.
    """
    employee_id = input("Enter employee ID: ")

    payslip = get_latest_payslip(employee_id)

    if payslip is None:
        print("No payslip found for this employee.\n")
        return

    print("\n====================================")
    print("            PAYSLIP")
    print("====================================")
    print(f"Employee ID: {payslip['employee_id']}")
    print(f"Name: {payslip['name']}")
    print(f"PPS Number: {payslip['pps_number']}")
    print(f"PRSI Class: {payslip['prsi_class']}")
    print(f"Payment Date: {payslip['payment_date']}")
    print("Frequency: Weekly")
    print()
    print(f"Hours Worked:       {payslip['hours_worked']}")
    print(f"Gross Pay:          €{float(payslip['gross_pay']):.2f}")
    print()

    print(f"PAYE:               €{float(payslip['paye']):.2f}")
    print(f"PRSI:               €{float(payslip['prsi']):.2f}")
    print(f"USC:                €{float(payslip['usc']):.2f}")
    print()

    print(f"Total Deductions:   " f"€{float(payslip['total_deductions']):.2f}")
    print()
    print(f"Net Pay:            €{float(payslip['net_pay']):.2f}")
    print()
    print(f"Employer Name: {EMPLOYER_NAME}")
    print(f"Employer Number: {EMPLOYER_NUMBER}")
    print("====================================\n")

    print("Payslip displayed successfully.\n")


def save_payslip_to_file():
    """
    Saves the most recent payslip of an employee to a text file.
    """
    employee_id = input("Enter employee ID: ")

    payslip = get_latest_payslip(employee_id)

    if payslip is None:
        print("No payslip found for this employee.\n")
        return

    filename = f"payslip_{employee_id}.txt"

    with open(filename, "w") as file:
        file.write("====================================\n")
        file.write("            PAYSLIP\n")
        file.write("====================================\n")
        file.write(f"Employee ID: {payslip['employee_id']}\n")
        file.write(f"Name: {payslip['name']}\n")
        file.write(f"PPS Number: {payslip['pps_number']}\n")
        file.write(f"PRSI Class: {payslip['prsi_class']}\n")
        file.write(f"Payment Date: {payslip['payment_date']}\n")
        file.write(f"Frequency: Weekly\n")
        file.write("\n")

        file.write(f"Hours Worked: {payslip['hours_worked']}\n")
        file.write(f"Gross Pay: €{payslip['gross_pay']}\n")
        file.write("\n")

        file.write(f"PAYE: €{payslip['paye']}\n")
        file.write(f"PRSI: €{payslip['prsi']}\n")
        file.write(f"USC: €{payslip['usc']}\n")
        file.write("\n")

        file.write(f"Total Deductions: €{payslip['total_deductions']}\n")
        file.write(f"Net Pay: €{payslip['net_pay']}\n")
        file.write("\n")

        file.write(f"Employer Name: {EMPLOYER_NAME}\n")
        file.write(f"Employer Number: {EMPLOYER_NUMBER}\n")
        file.write("====================================\n")

    print(f"Payslip saved successfully to {filename}.\n")


def save_all_employee_payslips_to_file():
    """
    Saves all payslips for a specific employee into a text file.
    """
    employee_id = input("Enter employee ID: ")

    payslips = []

    with open(PAYSLIP_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["employee_id"] == employee_id:
                payslips.append(row)

    if not payslips:
        print("No payslips found for this employee.\n")
        return

    filename = f"payslips_{employee_id}_all.txt"

    with open(filename, "w") as file:
        file.write(f"ALL PAYSLIPS FOR EMPLOYEE {employee_id}\n")
        file.write("=" * 50 + "\n\n")

        for p in payslips:
            file.write(f"Date: {p['payment_date']}\n")
            file.write(f"Hours Worked: {p['hours_worked']}\n")
            file.write(f"Gross Pay: €{p['gross_pay']}\n")
            file.write(f"PAYE: €{p['paye']}\n")
            file.write(f"PRSI: €{p['prsi']}\n")
            file.write(f"USC: €{p['usc']}\n")
            file.write(f"Total Deductions: €{p['total_deductions']}\n")
            file.write(f"Net Pay: €{p['net_pay']}\n")
            file.write("-" * 50 + "\n")

    print(f"All payslips saved successfully to {filename}.\n")


def show_menu():
    """
    Displays the main menu.
    """
    print("====================================")
    print("        PAYROLL SYSTEM MENU")
    print("====================================")
    print("1. View Employee List")
    print("2. Generate Employee Payslip")
    print("3. Display Latest Employee Payslip")
    print("4. Save Latest Employee Payslip to File")
    print("5. Save ALL Employee Payslips to Summary File")
    print("6. Exit")
    print("====================================")


def main():
    """
    Main program entry point.
    """
    initialise_payslip_file()

    while True:
        show_menu()

        choice = input("Select an option: ")

        if choice == "1":
            view_employee_list()

        elif choice == "2":
            generate_payslip()

        elif choice == "3":
            display_payslip()

        elif choice == "4":
            save_payslip_to_file()

        elif choice == "5":
            save_all_employee_payslips_to_file()

        elif choice == "6":
            print("Exiting payroll system...")
            break

        else:
            print("Invalid option. Please try again.\n")


if __name__ == "__main__":
    main()
