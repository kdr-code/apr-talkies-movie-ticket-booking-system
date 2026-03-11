CREATE DATABASE APR_Talkies;
USE APR_Talkies;

-- Client Table
CREATE TABLE Client (
    Customer_ID INT PRIMARY KEY,
    Name VARCHAR(50),
    Password VARCHAR(20),
    Phoneno VARCHAR(20)
);

-- Movies Table
CREATE TABLE Movies (
    MovieId INT PRIMARY KEY,
    MovieName VARCHAR(255),
    Language VARCHAR(50),
    Duration VARCHAR(32),
    Genre VARCHAR(100),
    Age_Rating VARCHAR(10),
    Format VARCHAR(10),
    Release_Date VARCHAR(30),
    Screen_Number INT,
    Show_Time VARCHAR(20),
    Normal_Seat INT,
    Executive_Seat INT,
    Recliner_Seat INT
);

-- Reservation Table
CREATE TABLE Reservation (
    ReservationId INT PRIMARY KEY,
    Name VARCHAR(50),
    MovieName VARCHAR(150),
    Show_Date VARCHAR(30),
    Show_Time VARCHAR(20),
    Seats VARCHAR(150),
    Total_Amount INT
);