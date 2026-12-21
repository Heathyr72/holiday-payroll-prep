# holiday-payroll-prep
Employee File, Holiday Payroll Prep
Video Demonstration
Video URL: [https://youtu.be/WMOF09UFYyw]
Project Description:
The Food & Beverage Holiday Payroll Prep program was developed to assist administrative personnel with calculating holiday compensation for employees working in different departments. The inspiration for this project came from my previous experience as an Administrative Assistant to a Food and Beverage Director. One of my responsibilities involved preparing employee payroll information for processing.
Preparing holiday payroll required additional attention because compensation varied depending on employment status, hours worked, and overtime. Performing these calculations manually created opportunities for mathematical errors and required additional time to verify employee information.
I wanted to develop a Python program that could simplify this process while incorporating the programming skills I have learned throughout this course. The program uses fictional employee information to demonstrate how an administrative employee could prepare a holiday payroll report.
Program Functionality
The program reads employee information from a CSV file containing twelve employees representing Administration, IT, Kitchen, Restaurant, Bar, and Deli departments.
Each employee record contains the following information:
Employee identification number
Employee name
Department
Hourly pay rate
Employment status
The program displays each employee's information individually and prompts the user to enter the number of hours worked on the holiday. When applicable, the program also requests the number of overtime hours included in the total hours worked.
After calculating each employee's holiday compensation, the program displays the individual payment and continues to the next employee. Once all employee records have been processed, the program calculates the combined holiday payroll total and generates a text report.
Holiday Compensation Rules
The following compensation rules were established specifically for this project.
Full-Time Employees
Employees who do not work on the holiday receive eight hours of regular pay.
Employees who work on the holiday receive twice their regular hourly rate for regular holiday hours worked.
Overtime hours worked on the holiday are compensated at two and one-half times the regular hourly rate.
Part-Time Employees
Employees who do not work on the holiday receive four hours of regular pay.
Employees who work on the holiday receive one and one-half times their regular hourly rate.
Part-time employees do not receive a separate overtime calculation under this project's compensation rules.
Project Files
TermProject.py
This is the primary Python program. It contains the Employee class and four functions responsible for processing employee information, validating user input, calculating holiday compensation, and generating the payroll report.
employees.csv
This file contains the employee records used by the program. Storing employee information in a separate CSV file allows employee records to be updated without modifying the Python source code.
holiday_report.txt
This text file is generated when the program successfully completes payroll processing. It contains employee identification numbers, names, departments, employment statuses, hours worked, individual holiday payments, and the combined payroll total.
requirements.txt
This file identifies the program's software dependencies. The program uses Python's built-in CSV module and does not require additional third-party packages.
README.md
This file provides documentation explaining the purpose, functionality, structure, and execution of the program.
Program Structure and Design Decisions
I used object-oriented programming to create an Employee class that organizes information associated with each employee. The class also validates employment status and hourly pay rates.
I separated the program into four functions to make the code easier to understand, maintain, and troubleshoot.
enter_hours() collects and validates hours entered by the user.
holiday_pay() determines the appropriate compensation based on employment status, hours worked, and applicable overtime.
write_report() creates the holiday payroll report and records the calculated payments.
main() coordinates the execution of the program and processes the employee records.
I selected a CSV file because employee information can be organized into rows and columns similar to a spreadsheet. I selected a text file for the final report because it provides a simple format that can be opened, reviewed, and printed.
The program incorporates conditional statements, loops, lists, dictionaries, mathematical calculations, functions, classes, exception handling, and file processing.
Error Handling
The program uses exception handling to identify invalid numerical entries. Users are prompted to enter a valid number when incorrect information is entered.
Holiday hours must be between zero and twenty-four. Overtime hours cannot exceed the total number of holiday hours worked.
The Employee class also checks for invalid employment statuses and hourly pay rates that are less than or equal to zero. If an invalid employee record is identified, the program displays an error message and stops processing so the information can be corrected.
How to Run the Program
Open the project folder in GitHub Codespaces or another Python environment.
Verify that TermProject.py and employees.csv are located in the same directory.
Open the terminal.
Enter the following command:
```bash
python3 TermProject.py
```
Enter the holiday hours worked for each employee.
Enter overtime hours when prompted.
Continue until all employees have been processed.
Open holiday_report.txt to review the completed payroll report.
Each successful execution replaces the previous payroll report.
Testing and Results
During testing, I entered different combinations of holiday hours for full-time and part-time employees, including employees who did not work on the holiday.
The program identified an employment status capitalization error in the CSV file. After correcting the employee record, I restarted the program and successfully processed all twelve employees.
The completed test generated a combined holiday payroll total of $2,848.11. The individual employee payments were added together to verify that they matched the total displayed in the terminal and recorded in the payroll report.
Future Improvements
Future improvements could include department-specific payroll totals, additional holiday compensation options, payroll history, and a graphical user interface. These features could provide administrative personnel with additional reporting capabilities and simplify the data entry process.