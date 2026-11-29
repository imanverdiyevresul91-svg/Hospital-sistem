doctors = []
patients = []
appointments = []

def add_doctor():
    print("\n--- Yeni Doktor Elave Et ---")
    name = input("Doktorun adini daxil edin: ")
    specialty = input("Ixtisasini daxil edin: ")
    
    doctor = {
        "id": len(doctors) + 1,
        "name": name,
        "specialty": specialty
    }
    doctors.append(doctor)
    print("Doktor ugurla elave olundu!\n")

def add_patient():
    print("\n--- Yeni Xeste Elave Et ---")
    name = input("Xestenin adini daxil edin: ")
    age = input("Yasini daxil edin: ")
    
    patient = {
        "id": len(patients) + 1,
        "name": name,
        "age": age
    }
    patients.append(patient)
    print("Xeste ugurla elave olundu!\n")

def show_doctors():
    print("\n--- Butun Doktorlar ---")
    if not doctors:
        print("Hec bir doktor yoxdur.")
    else:
        for d in doctors:
            print(f"ID: {d['id']} | Ad: {d['name']} | Ixtisas: {d['specialty']}")
    print()

def show_patients():
    print("\n--- Butun Xesteler ---")
    if not patients:
        print("Hec bir xeste yoxdur.")
    else:
        for p in patients:
            print(f"ID: {p['id']} | Ad: {p['name']} | Yas: {p['age']}")
    print()

def create_appointment():
    print("\n--- Randevu Yarat ---")
    if not doctors or not patients:
        print("Xeta: Randevu yaratmaq ucun evvelce doktor ve xeste elave etmelisiniz!\n")
        return
    
    show_doctors()
    d_id = int(input("Doktor ID-ni daxil edin: "))
    
    show_patients()
    p_id = int(input("Xeste ID-ni daxil edin: "))
    
    date = input("Tarixi daxil edin (meselen, 2026-06-05): ")
    
    appointment = {
        "doctor_id": d_id,
        "patient_id": p_id,
        "date": date
    }
    appointments.append(appointment)
    print("Randevu ugurla yaradildi!\n")

def show_appointments():
    print("\n--- Butun Randevular ---")
    if not appointments:
        print("Hec bir randevu yoxdur.")
    else:
        for a in appointments:
            print(f"Doktor ID: {a['doctor_id']} | Xeste ID: {a['patient_id']} | Tarix: {a['date']}")
    print()

def main():
    while True:
        print("1. Add Doctor")
        print("2. Add Patient")
        print("3. Show All Doctors")
        print("4. Show All Patients")
        print("5. Create Appointment")
        print("6. Show All Appointments")
        print("0. Exit")
        
        choice = input("Seciminizi daxil edin: ")
        
        if choice == '1':
            add_doctor()
        elif choice == '2':
            add_patient()
        elif choice == '3':
            show_doctors()
        elif choice == '4':
            show_patients()
        elif choice == '5':
            create_appointment()
        elif choice == '6':
            show_appointments()
        elif choice == '0':
            print("Proqramdan cixilir...")
            break
        else:
            print("Yanlis secim! Zehmet olmasa yeniden cehd edin.\n")

if __name__ == "__main__":
    main()
