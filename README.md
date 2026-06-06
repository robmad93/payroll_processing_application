# payroll_processing_application

Simple CLI program that generates payslips from an employees.csv file.

## Features

- View employee list
- Generate employee payslips
- Calculate:
  - Gross Pay
  - PAYE
  - PRSI
  - USC
  - Total Deductions
  - Net Pay
- Display the latest payslip for an employee
- Save the latest payslip to a text file
- Save all payslips for an employee to a summary file
- Input validation for hours worked

## Technologies

- Python 3
- CSV file storage
- Procedural programming (functions, no classes)

## Files

- `payroll_system.py` – Main application
- `employees.csv` – Employee database
- `payslips.csv` – Generated payslip records

## Running the Program

```bash
python payroll_system.py
```

## Sample Employee Data

The application includes a mock employee database containing 10 employees for testing purposes.

## Program Flowchart

<img width="1156" height="1044" alt="program_flowchart" src="https://github.com/user-attachments/assets/5d7d649b-79d0-4241-b7c6-dd7932053e06" />

## Example Screenshots

- <img width="313" height="525" alt="normal_pay" src="https://github.com/user-attachments/assets/b3087676-4475-4d98-a89f-e42df52fcc10" />


- <img width="490" height="386" alt="invalid_hours" src="https://github.com/user-attachments/assets/28e0a835-26fc-4c64-ab8d-2bf874834439" />


- <img width="337" height="536" alt="overtime_pay" src="https://github.com/user-attachments/assets/69467c96-edca-4f68-97f1-c90c83b2ca21" />
