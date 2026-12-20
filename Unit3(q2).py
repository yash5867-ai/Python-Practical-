
class Employee:
    def __init__(self, name, dept, salary):
        self.name = name
        self.dept = dept
        self.salary = salary

    def calculate_salary(self):
        return self.salary


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return self.salary + self.salary*0.20 + self.salary*0.10 + 2000


class PartTimeEmployee(Employee):
    def __init__(self, name, dept, rate, hours):
        super().__init__(name, dept, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, name, dept, stipend, attendance):
        super().__init__(name, dept, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.salary * self.attendance / 100


employees = [
    FullTimeEmployee("Rahul", "IT", 30000),
    PartTimeEmployee("Aman", "HR", 200, 80),
    Intern("Ravi", "IT", 10000, 90)
]

total = 0
print("\nMONTHLY PAYROLL REPORT")

for e in employees:
    salary = e.calculate_salary()
    print(e.name, e.dept, salary)
    total += salary

print("Total Expenditure:", total)
