import os
class HospitalError(Exception):
    pass

class DuplicateIDError(HospitalError):
    pass
class EntityNotFoundError(HospitalError):
    pass

class Patient:
    def __init__(self, patient_id, name, age, gender, disease):
        self.patient_id = str(patient_id)
        self.name = name
        self.age = int(age)
        self.gender = gender
        self.disease = disease

    def __str__(self):
        return f"[ID: {self.patient_id}] Name: {self.name}, Age: {self.age}, Disease: {self.disease}"
    
class Doctor:
    def __init__(self, doctor_id, name, age, gender, specialty):
        self.doctor_id = str(doctor_id)
        self.name = name
        self.age = int(age)
        self.gender = gender
        self.specialty = specialty

    def __str__(self):
        return f"[ID: {self.doctor_id}] Dr. {self.name}, Specialty: {self.specialty}"
class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, date):
        self.appointment_id = str(appointment_id)
        self.patient_id = str(patient_id)
        self.doctor_id = str(doctor_id)
        self.date = date

    def __str__(self):
        return f"[Appt ID: {self.appointment_id}] Patient: {self.patient_id} with Doctor: {self.doctor_id} on {self.date}"
class HospitalSystem:
    def __init__(self):

        self.patients = {}
        self.doctors = {}
        self.appointments = []
        self.load_data()

    def load_data(self):
        try:
        
            if os.path.exists("doctors.txt"):
                with open("doctors.txt", "r") as f:
                    for line in f:
                        data = line.strip().split('|')
                        if len(data) >= 5:
                            self.doctors[data[0]] = Doctor(*data[:5])
            
        
            if os.path.exists("patients.txt"):
                with open("patients.txt", "r") as f:
                    for line in f:
                        line = line.replace('---z', '').strip()
                        data = line.split('|')
                        if len(data) >= 5:
                            self.patients[data[0]] = Patient(*data[:5])
            if os.path.exists("appointments.txt"):
                with open("appointments.txt", "r") as f:
                    for line in f:
                        line = line.replace('z=', '').strip()
                        data = line.split('|')
                        if len(data) >= 4:
                            self.appointments.append(Appointment(*data))
        except Exception as e:
            print(f"Error loading files: {e}")

    def save_data(self):
        try:
            with open("patients.txt", "w") as f:
                for p in self.patients.values():
                    f.write(f"{p.patient_id}|{p.name}|{p.age}|{p.gender}|{p.disease}\n")
            
            with open("doctors.txt", "w") as f:
                for d in self.doctors.values():
                    f.write(f"{d.doctor_id}|{d.name}|{d.age}|{d.gender}|{d.specialty}\n")
            
            with open("appointments.txt", "w") as f:
                for a in self.appointments:
                    f.write(f"{a.appointment_id}|{a.patient_id}|{a.doctor_id}|{a.date}\n")
        except IOError as e:
            print(f"Error saving data: {e}")

    def add_patient(self):
        try:
            p_id = input("Enter Patient ID: ")
            if p_id in self.patients:
                raise DuplicateIDError("Patient ID already exists!")
            
            name = input("Enter Name: ")
            age = input("Enter Age: ")
            gender = input("Enter Gender: ")
            disease = input("Enter Disease: ")
            
            new_patient = Patient(p_id, name, age, gender, disease)
            self.patients[p_id] = new_patient
            print("Patient added successfully.")
        except ValueError:
            print("Error: Age must be a number.")
        except HospitalError as e:
            print(f"Error: {e}")

    def add_doctor(self):
        try:
            d_id = input("Enter Doctor ID: ")
            if d_id in self.doctors:
                raise DuplicateIDError("Doctor ID already exists!")
            
            name = input("Enter Name: ")
            age = input("Enter Age: ")
            gender = input("Enter Gender: ")
            specialty = input("Enter Specialty: ")
            
            new_doctor = Doctor(d_id, name, age, gender, specialty)
            self.doctors[d_id] = new_doctor
            print("Doctor added successfully.")
        except ValueError:
            print("Error: Age must be a number.")
        except HospitalError as e:
            print(f"Error: {e}")

    def schedule_appointment(self):
        try:
            a_id = input("Enter Appointment ID: ")
            p_id = input("Enter Patient ID: ")
            d_id = input("Enter Doctor ID: ")
            date = input("Enter Date (YYYY-MM-DD): ")

            if p_id not in self.patients:
                raise EntityNotFoundError("Patient does not exist!")
            if d_id not in self.doctors:
                raise EntityNotFoundError("Doctor does not exist!")

            new_appt = Appointment(a_id, p_id, d_id, date)
            self.appointments.append(new_appt)
            print("Appointment scheduled successfully.")
        except HospitalError as e:
            print(f"Error: {e}")

    def display_menu(self):
        print("\n--- Hospital Management System ---")
        print("1. Add Patient")
        print("2. Add Doctor")
        print("3. Schedule Appointment")
        print("4. View Patients")
        print("5. View Doctors")
        print("6. View Appointments")
        print("7. Exit & Save")
        return input("Select an option: ")
if __name__ == "__main__":
    system = HospitalSystem()
    
    while True:
        choice = system.display_menu()
        
        if choice == '1':
            system.add_patient()
        elif choice == '2':
            system.add_doctor()
        elif choice == '3':
            system.schedule_appointment()
        elif choice == '4':
            for p in system.patients.values(): print(p)
        elif choice == '5':
            for d in system.doctors.values(): print(d)
        elif choice == '6':
            for a in system.appointments: print(a)
        elif choice == '7':
            system.save_data()
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid option, try again.")