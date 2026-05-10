-- Blood Donation Database Schema (MySQL)
-- Created for Data Warehouse Course Project

CREATE DATABASE IF NOT EXISTS BloodDonationDB;
USE BloodDonationDB;

-- 1. Blood_Type Table
-- Stores the valid blood types to ensure data consistency.
CREATE TABLE Blood_Type (
    BloodTypeID INT AUTO_INCREMENT PRIMARY KEY,
    TypeName VARCHAR(5) NOT NULL UNIQUE -- e.g., 'A+', 'O-', 'AB+'
);

-- 2. Hospital Table
-- Stores information about nearby hospitals that request blood.
CREATE TABLE Hospital (
    HospitalID INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Address VARCHAR(255),
    City VARCHAR(50),
    ContactNumber VARCHAR(20)
);

-- 3. Blood_Bank Table
-- Stores information about blood banks where donations are held.
CREATE TABLE Blood_Bank (
    BloodBankID INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Address VARCHAR(255),
    City VARCHAR(50),
    ContactNumber VARCHAR(20),
    HospitalID INT, -- A blood bank might be located inside a specific hospital
    FOREIGN KEY (HospitalID) REFERENCES Hospital(HospitalID) ON DELETE SET NULL
);

-- 4. Donor Table
-- Stores donor records.
CREATE TABLE Donor (
    DonorID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    BloodTypeID INT NOT NULL,
    Gender ENUM('M', 'F', 'Other'),
    DateOfBirth DATE,
    ContactNumber VARCHAR(20),
    Email VARCHAR(100),
    Address VARCHAR(255),
    LastDonationDate DATE,
    FOREIGN KEY (BloodTypeID) REFERENCES Blood_Type(BloodTypeID) ON DELETE RESTRICT
);

-- 5. Patient Table
-- Stores patient records who need blood.
CREATE TABLE Patient (
    PatientID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    BloodTypeID INT NOT NULL,
    HospitalID INT NOT NULL, -- The hospital where the patient is admitted
    Gender ENUM('M', 'F', 'Other'),
    DateOfBirth DATE,
    ContactNumber VARCHAR(20),
    FOREIGN KEY (BloodTypeID) REFERENCES Blood_Type(BloodTypeID) ON DELETE RESTRICT,
    FOREIGN KEY (HospitalID) REFERENCES Hospital(HospitalID) ON DELETE CASCADE
);

-- 6. Blood_Inventory Table
-- Tracks the available blood quantity in each blood bank.
CREATE TABLE Blood_Inventory (
    InventoryID INT AUTO_INCREMENT PRIMARY KEY,
    BloodBankID INT NOT NULL,
    BloodTypeID INT NOT NULL,
    Quantity_mL INT DEFAULT 0, -- Quantity of blood in milliliters
    LastUpdated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (BloodBankID) REFERENCES Blood_Bank(BloodBankID) ON DELETE CASCADE,
    FOREIGN KEY (BloodTypeID) REFERENCES Blood_Type(BloodTypeID) ON DELETE RESTRICT,
    UNIQUE(BloodBankID, BloodTypeID) -- Ensures one inventory record per blood type per bank
);

-- 7. Donation_History Table
-- Records every time a donor gives blood.
CREATE TABLE Donation_History (
    DonationID INT AUTO_INCREMENT PRIMARY KEY,
    DonorID INT NOT NULL,
    BloodBankID INT NOT NULL,
    DonationDate DATE NOT NULL,
    Quantity_mL INT NOT NULL, -- Amount of blood donated
    FOREIGN KEY (DonorID) REFERENCES Donor(DonorID) ON DELETE CASCADE,
    FOREIGN KEY (BloodBankID) REFERENCES Blood_Bank(BloodBankID) ON DELETE CASCADE
);

-- 8. Blood_Request Table
-- Records requests made by hospitals/patients for blood.
CREATE TABLE Blood_Request (
    RequestID INT AUTO_INCREMENT PRIMARY KEY,
    PatientID INT NOT NULL,
    HospitalID INT NOT NULL,
    BloodTypeID INT NOT NULL,
    RequestDate DATE NOT NULL,
    Quantity_mL INT NOT NULL,
    Status ENUM('Pending', 'Fulfilled', 'Cancelled') DEFAULT 'Pending',
    FulfilledDate DATE,
    FOREIGN KEY (PatientID) REFERENCES Patient(PatientID) ON DELETE CASCADE,
    FOREIGN KEY (HospitalID) REFERENCES Hospital(HospitalID) ON DELETE CASCADE,
    FOREIGN KEY (BloodTypeID) REFERENCES Blood_Type(BloodTypeID) ON DELETE RESTRICT
);

-- Inserting Initial Data for Blood Types
INSERT INTO Blood_Type (TypeName) VALUES 
('A+'), ('A-'), ('B+'), ('B-'), ('AB+'), ('AB-'), ('O+'), ('O-');
