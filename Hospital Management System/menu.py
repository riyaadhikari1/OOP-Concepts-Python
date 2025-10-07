from hospital_manager import HospitalManager


def prompt_continue():
    choice = input("Press Enter to go back to menu or type 'exit' to quit: ").strip().lower()
    if choice == 'exit':
        print("Exiting the program.")
        return False
    return True


def main():
    manager = HospitalManager()

    while True:
        print("\n***Hospital Management Menu***")
        print("1. Add patient")
        print("2. List patients")
        print("3. Delete patient by ID")
        print("4. Find patient by ID")
        print("5. Update patient's illness by ID")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            manager.add_patient()
        elif choice == '2':
            manager.list_patients()
        elif choice == '3':
            pid = input("Enter patient ID to delete: ").strip()
            manager.delete_patient_by_id(pid)
        elif choice == '4':
            pid = input("Enter patient ID to find: ").strip()
            patient = manager.find_patient_by_id(pid)
            if patient:
                print(patient)
            else:
                print("Patient not found.")
        elif choice == '5':
            pid = input("Enter patient ID to update illness: ").strip()
            new_illness = input("Enter new illness/condition: ").strip()
            manager.update_illness_by_id(pid, new_illness)
        elif choice == '6':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 6.")

        if choice != '6' and not prompt_continue():
            break


if __name__ == "__main__":
    main()
