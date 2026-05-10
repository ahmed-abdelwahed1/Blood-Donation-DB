import random
from datetime import datetime, timedelta

def generate_sql():
    sql = ["USE BloodDonationDB;\n"]
    
    # Blood Types
    # 1: A+, 2: A-, 3: B+, 4: B-, 5: AB+, 6: AB-, 7: O+, 8: O-
    
    # 1. Hospitals (15)
    hospitals = [
        "Cairo General Hospital", "Alexandria Medical Center", "Giza Care Hospital", 
        "Shubra Clinic", "Luxor General", "Aswan Health Center", "Tanta Medical", 
        "Mansoura Care", "Port Said Clinic", "Suez Hospital", "Ismailia General",
        "Faiyum Clinic", "Zagazig Medical", "Damietta Health", "Minya Care"
    ]
    cities = ["Cairo", "Alexandria", "Giza", "Cairo", "Luxor", "Aswan", "Tanta", "Mansoura", "Port Said", "Suez", "Ismailia", "Faiyum", "Zagazig", "Damietta", "Minya"]
    
    sql.append("-- Inserting Hospitals")
    for i in range(15):
        sql.append(f"INSERT INTO Hospital (Name, Address, City, ContactNumber) VALUES ('{hospitals[i]}', '{cities[i]} St {i+1}', '{cities[i]}', '01{random.randint(0,2)}{random.randint(10000000,99999999)}');")
    
    # 2. Blood Banks (10)
    sql.append("\n-- Inserting Blood Banks")
    for i in range(10):
        sql.append(f"INSERT INTO Blood_Bank (Name, Address, City, ContactNumber, HospitalID) VALUES ('{cities[i]} Blood Bank', '{cities[i]} Rd {i}', '{cities[i]}', '01{random.randint(0,2)}{random.randint(10000000,99999999)}', {i+1});")
        
    # 3. Donors (150)
    first_names_m = ["Ahmed", "Mohamed", "Mahmoud", "Ali", "Hassan", "Omar", "Youssef", "Tariq", "Kareem", "Mostafa", "Ibrahim"]
    first_names_f = ["Fatima", "Aisha", "Mariam", "Nour", "Salma", "Hoda", "Mona", "Yasmin", "Laila", "Nadia", "Dina"]
    last_names = ["Saad", "Abdelrahman", "Ibrahim", "Hassan", "Ali", "Saleh", "Fawzy", "Kamal", "Tawfiq", "Adel"]
    
    sql.append("\n-- Inserting Donors (150 people)")
    for i in range(1, 151):
        gender = random.choice(['M', 'F'])
        fname = random.choice(first_names_m) if gender == 'M' else random.choice(first_names_f)
        lname = random.choice(last_names)
        b_type = random.randint(1, 8)
        dob = datetime(1970, 1, 1) + timedelta(days=random.randint(0, 15000))
        last_donation = datetime(2025, 1, 1) + timedelta(days=random.randint(0, 365))
        contact = f"011{random.randint(10000000,99999999)}"
        sql.append(f"INSERT INTO Donor (FirstName, LastName, BloodTypeID, Gender, DateOfBirth, ContactNumber, Email, Address, LastDonationDate) VALUES ('{fname}', '{lname}', {b_type}, '{gender}', '{dob.strftime('%Y-%m-%d')}', '{contact}', 'donor{i}@example.com', '{random.choice(cities)} address', '{last_donation.strftime('%Y-%m-%d')}');")

    # 4. Patients (150)
    sql.append("\n-- Inserting Patients (150 people)")
    for i in range(1, 151):
        gender = random.choice(['M', 'F'])
        fname = random.choice(first_names_m) if gender == 'M' else random.choice(first_names_f)
        lname = random.choice(last_names)
        b_type = random.randint(1, 8)
        hospital = random.randint(1, 15)
        dob = datetime(1950, 1, 1) + timedelta(days=random.randint(0, 25000))
        contact = f"012{random.randint(10000000,99999999)}"
        sql.append(f"INSERT INTO Patient (FirstName, LastName, BloodTypeID, HospitalID, Gender, DateOfBirth, ContactNumber) VALUES ('{fname}', '{lname}', {b_type}, {hospital}, '{gender}', '{dob.strftime('%Y-%m-%d')}', '{contact}');")

    # 5. Inventory
    sql.append("\n-- Inserting Blood Inventory (8 types x 10 banks = 80 records)")
    for bank_id in range(1, 11):
        for type_id in range(1, 9):
            qty = random.randint(0, 5000)
            sql.append(f"INSERT INTO Blood_Inventory (BloodBankID, BloodTypeID, Quantity_mL) VALUES ({bank_id}, {type_id}, {qty});")

    # 6. Donation History (400 records)
    sql.append("\n-- Inserting Donation History")
    for i in range(1, 401):
        donor = random.randint(1, 150)
        bank = random.randint(1, 10)
        date = datetime(2025, 1, 1) + timedelta(days=random.randint(0, 365))
        qty = random.choice([400, 450, 500])
        sql.append(f"INSERT INTO Donation_History (DonorID, BloodBankID, DonationDate, Quantity_mL) VALUES ({donor}, {bank}, '{date.strftime('%Y-%m-%d')}', {qty});")

    # 7. Blood Requests (400 records)
    sql.append("\n-- Inserting Blood Requests")
    for i in range(1, 401):
        patient = random.randint(1, 150)
        hospital = random.randint(1, 15)
        type_id = random.randint(1, 8)
        req_date = datetime(2025, 1, 1) + timedelta(days=random.randint(0, 365))
        qty = random.choice([500, 1000, 1500])
        status = random.choice(['Pending', 'Fulfilled', 'Cancelled'])
        ful_date = 'NULL'
        if status == 'Fulfilled':
            f_d = req_date + timedelta(days=random.randint(0, 5))
            ful_date = f"'{f_d.strftime('%Y-%m-%d')}'"
        sql.append(f"INSERT INTO Blood_Request (PatientID, HospitalID, BloodTypeID, RequestDate, Quantity_mL, Status, FulfilledDate) VALUES ({patient}, {hospital}, {type_id}, '{req_date.strftime('%Y-%m-%d')}', {qty}, '{status}', {ful_date});")

    with open("blood_donation_data.sql", "w") as f:
        f.write("\n".join(sql))

if __name__ == "__main__":
    generate_sql()
