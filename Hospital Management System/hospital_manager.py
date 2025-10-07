from patient import Patient


class HospitalManager:
    def __init__(self):
        self.patients = []

    def add_patient(self):
        print("Enter patient data:")
        patient_id = input("Patient ID: ").strip()
        
        # Check if patient ID already exists
        if any(p.patient_id == patient_id for p in self.patients):
            print("Patient with ID {patient_id} already exists.")
            return

        name = input("Name: ").strip()

        while True:
            try:
                age = int(input("Age: ").strip())
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer for age.")

        illness = input("Illness/Condition: ").strip()

        self.patients.append(Patient(patient_id, name, age, illness))
        print("Patient {name} added successfully.")

    def list_patients(self):
        if not self.patients:
            print("No patients in the system.")
            return
        for patient in self.patients:
            print(patient)

    def find_patient_by_id(self, patient_id):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                return patient
        return None

    def delete_patient_by_id(self, patient_id):
        patient = self.find_patient_by_id(patient_id)
        if patient:
            self.patients.remove(patient)
            print("Deleted patient with ID {patient_id}.")
        else:
            print("Patient with ID {patient_id} not found.")

    def update_illness_by_id(self, patient_id, new_illness):
        patient = self.find_patient_by_id(patient_id)
        if patient:
            patient.illness = new_illness
            print("Updated illness for patient ID {patient_id}.")
        else:
            print("Patient with ID {patient_id} not found.")
