import csv
from pathlib import Path


# Requirement 1: Bonus Function
def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)

    if "cap" in options:
        total = min(total, options["cap"])

    return total


print("Bonus:", bonus(30000, 0.1, 100, 200, cap=5000))


# Requirement 2: Employee Class
# Custom Exception
class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


# Manager Inheritance
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Name: {self.name}, Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


employee = Employee("Arun", 30000)
manager = Manager("Rahul", 60000, 5)

print("Annual Salary:", employee.annual_salary())
print("Manager Details:", manager.get_details())


# Read CSV File
csv_path = Path(__file__).resolve().parent / "employees.csv"

with open(csv_path, "r", newline="") as file:
    reader = csv.DictReader(file)
    employees = list(reader)


# Requirement 4: List Comprehension
above_50000 = [
    emp["name"]
    for emp in employees
    if int(emp["salary"]) > 50000
]

print("Above 50000:", above_50000)


# Map and Lambda: 10% Salary Raise
raised_salaries = list(
    map(
        lambda emp: (
            emp["name"],
            int(emp["salary"]) * 1.10
        ),
        employees
    )
)

print("10% Raise:", raised_salaries)


# Filter and Lambda: Chennai Employees
chennai_employees = list(
    map(
        lambda emp: emp["name"],
        filter(
            lambda emp: emp["city"] == "Chennai",
            employees
        )
    )
)

print("Chennai:", chennai_employees)


# Requirement 5: For Loop, Continue and Break
print("Loop:")

for emp in employees:
    salary = int(emp["salary"])

    if salary == 0:
        continue

    print(emp["name"])

    if salary >= 85000:
        break


# Try, Except and Finally
try:
    invalid_employee = Employee("Test", -500)

except InvalidSalaryError as error:
    print("Error:", error)

finally:
    print("Transaction finished")