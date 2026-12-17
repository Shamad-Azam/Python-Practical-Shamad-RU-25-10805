
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 3
# Question No: 3.2

class Employee:

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly Salary:", round(self.calculate_salary(), 2))


class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):

    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * (self.attendance / 100)


employees = []

while True:

    print("\n===== UNIVERSITY PAYROLL SYSTEM =====")
    print("1. Add Full-Time Employee")
    print("2. Add Part-Time Employee")
    print("3. Add Intern")
    print("4. Display Payroll Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            salary = float(input("Enter Base Salary: "))
            hra = float(input("Enter HRA: "))
            da = float(input("Enter DA: "))
            bonus = float(input("Enter Bonus: "))

            if min(salary, hra, da, bonus) < 0:
                print("Salary details cannot be negative.")
                continue

            employee = FullTimeEmployee(
                emp_id, name, department, salary, hra, da, bonus
            )

            employees.append(employee)
            print("Full-Time Employee Added Successfully.")

        except ValueError:
            print("Please enter valid numeric values.")

    elif choice == "2":
        try:
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            rate = float(input("Enter Hourly Rate: "))
            hours = float(input("Enter Hours Worked: "))

            if rate < 0 or hours < 0:
                print("Rate and hours cannot be negative.")
                continue

            employee = PartTimeEmployee(
                emp_id, name, department, rate, hours
            )

            employees.append(employee)
            print("Part-Time Employee Added Successfully.")

        except ValueError:
            print("Please enter valid numeric values.")

    elif choice == "3":
        try:
            emp_id = input("Enter Intern ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            stipend = float(input("Enter Fixed Stipend: "))
            attendance = float(input("Enter Attendance Percentage: "))

            if stipend < 0 or not 0 <= attendance <= 100:
                print("Enter valid stipend and attendance.")
                continue

            employee = Intern(
                emp_id, name, department, stipend, attendance
            )

            employees.append(employee)
            print("Intern Added Successfully.")

        except ValueError:
            print("Please enter valid numeric values.")

    elif choice == "4":
        print("\n===== MONTHLY PAYROLL REPORT =====")

        if len(employees) == 0:
            print("No employee records found.")
        else:
            total_expenditure = 0

            for employee in employees:
                employee.display_info()
                total_expenditure += employee.calculate_salary()

            print("\nTotal Monthly Expenditure:",
                  round(total_expenditure, 2))

    elif choice == "5":
        print("Payroll System Closed.")
        break

    else:
        print("Invalid choice. Please try again.")
