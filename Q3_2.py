
# Name: Shraddha Dewangan
# Roll No: 11387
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
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly Salary: Rs.", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return (
            self.base_salary + self.hra +
            self.da + self.bonus
        )


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department,
                 stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = [
    FullTimeEmployee(
        101, "Amit", "IT", 30000, 8000, 5000, 3000
    ),
    PartTimeEmployee(
        102, "Priya", "HR", 500, 60
    ),
    Intern(
        103, "Rahul", "Development", 10000, 0.90
    )
]

print("\n===== UNIVERSITY PAYROLL REPORT =====")

total_expenditure = 0

for employee in employees:
    print("\n-----------------------------")
    employee.display_info()
    total_expenditure += employee.calculate_salary()

print("\n================================")
print("Total Employees:", len(employees))
print("Total Monthly Expenditure: Rs.", total_expenditure)
print("================================")
