from employee import *


class EmployeesManager:
    def __init__(self):
        self.employees = []

    def add_employee(self):
        print('Enter employee data')
        name = input("Enter employee name: ")

        while True:
            try:
                age = int(input("Enter employee age: "))
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer for age.")

        while True:
            try:
                salary = float(input("Enter employee salary: "))
                break
            except ValueError:
                print("Invalid input. Please enter a valid number for salary.")

        self.employees.append(Employee(name, age, salary))
        print(f"Employee {name} added successfully.")

    def list_employees(self):
        if len(self.employees) == 0:
            print("Employee list is empty!")
            return
        else:
            for emp in self.employees:
                print(emp)

    def delete_employee_by_name(self, name):
        emp = self.find_employee_by_name(name)
        if emp:
            self.employees.remove(emp)
            print(f"\tDeleted employee {emp.name}")
        else:
            print("Error: Employee not found")

    def find_employee_by_name(self, name):
        for emp in self.employees:
            if emp.name == name:
                return emp
        return None

    def update_salary_by_name(self, name, salary):
        emp = self.find_employee_by_name(name)
        if emp is None:
            print('Error: No employee found')
        else:
            emp.salary = salary
            print(f"Salary updated for employee {name} to {salary}.")
