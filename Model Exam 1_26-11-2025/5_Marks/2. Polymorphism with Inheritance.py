# Parent class
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


# Child class 1
class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

# Overriding the method
    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}, Department: {self.department}"


# Child class 2
class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

# Overriding the method
    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}, Language: {self.programming_language}"


emp1 = Manager("Rahul", 50000, "HR")
emp2 = Developer("Priya", 60000, "Python")
emp3 = Developer("Arun", 55000, "Java")

employees = [emp1, emp2, emp3]

for emp in employees:
    print(emp.get_details())
