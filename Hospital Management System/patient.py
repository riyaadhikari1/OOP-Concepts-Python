class Patient:
    def __init__(self, patient_id, name, age, illness):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.illness = illness

    def __str__(self):
        return f"Patient {self.patient_id}: {self.name}, Age: {self.age}, Illness: {self.illness}"
