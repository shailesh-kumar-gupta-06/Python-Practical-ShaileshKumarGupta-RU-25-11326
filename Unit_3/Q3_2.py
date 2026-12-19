# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6} {self.name:<12} {self.department:<12} {type(self).__name__:<20} {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, salary, hra, da, bonus):
        super().__init__(emp_id, name, department, salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate, self.hours = rate, hours

    def calculate_salary(self):
        return self.rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100

employees = [
    FullTimeEmployee(101, "Rahul", "CSE", 40000, 8000, 4000, 3000),
    PartTimeEmployee(102, "Aman", "IT", 500, 60),
    Intern(103, "Shailesh", "CSE", 10000, 90)
]

print("MONTHLY PAYROLL REPORT")
print(f"{'ID':<6} {'Name':<12} {'Department':<12} {'Employee Type':<20} Salary")

for e in employees:
    e.display_info()

print("\nTotal Expenditure:", sum(e.calculate_salary() for e in employees))
