from employee import *
from employee_manager import EmployeesManager


def prompt_continue():
    choice = input(
        "Press Enter to go back to menu or type 'exit' to quit: ").strip().lower()
    if choice == 'exit':
        print("Exiting the program.")
        return False
    return True


def main():
    manager = EmployeesManager()

    while True:
        print("\n***Employee Management Menu***")
        print("1. Add employee")
        print("2. List employees")
        print("3. Delete employees by name")
        print("4. Find employee by name")
        print("5. Update salary by name")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            manager.add_employee()
        elif choice == '2':
            manager.list_employees()
        elif choice == '3':
            name = input("Enter employee name to delete: ")
            manager.delete_employee_by_name(name)
        elif choice == '4':
            name = input("Enter employee name to search: ")
            emp = manager.find_employee_by_name(name)
            if emp:
                print(emp)
            else:
                print("Employee not found.")
        elif choice == '5':
            name = input("Enter employee name to update salary: ")
            try:
                new_salary = float(input("Enter new salary: "))
                manager.update_salary_by_name(name, new_salary)
            except ValueError:
                print("Invalid salary input.")
        elif choice == '6':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 6.")

        if choice != '6' and not prompt_continue():
            break


if __name__ == "__main__":
    main()
