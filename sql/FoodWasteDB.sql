--1 : Create Database
CREATE DATABASE FoodWasteDB;
GO

USE FoodWasteDB;
GO

--2 : Providers Table
CREATE TABLE Providers
(
    Provider_ID INT NOT NULL PRIMARY KEY,

    Name VARCHAR(255) NOT NULL,

    Type VARCHAR(100) NOT NULL,

    Address VARCHAR(255) NOT NULL,

    City VARCHAR(100) NOT NULL,

    Contact VARCHAR(50) NOT NULL
);
GO

--3 : Receivers Table
CREATE TABLE Receivers
(
    Receiver_ID INT NOT NULL PRIMARY KEY,

    Name VARCHAR(255) NOT NULL,

    Type VARCHAR(100) NOT NULL,

    City VARCHAR(100) NOT NULL,

    Contact VARCHAR(50) NOT NULL
);
GO

--4 : Food Listings Table
CREATE TABLE Food_Listings
(
    Food_ID INT NOT NULL PRIMARY KEY,

    Food_Name VARCHAR(255) NOT NULL,

    Quantity INT NOT NULL,

    Expiry_Date DATE NOT NULL,

    Provider_ID INT NOT NULL,

    Provider_Type VARCHAR(100) NOT NULL,

    Location VARCHAR(100) NOT NULL,

    Food_Type VARCHAR(50) NOT NULL,

    Meal_Type VARCHAR(50) NOT NULL,

    CONSTRAINT FK_FoodListings_Providers
    FOREIGN KEY (Provider_ID)
    REFERENCES Providers(Provider_ID)
);
GO

--5 : Claims Table
CREATE TABLE Claims
(
    Claim_ID INT NOT NULL PRIMARY KEY,

    Food_ID INT NOT NULL,

    Receiver_ID INT NOT NULL,

    Status VARCHAR(50) NOT NULL,

    Timestamp DATETIME NOT NULL,

    CONSTRAINT FK_Claims_Food
    FOREIGN KEY (Food_ID)
    REFERENCES Food_Listings(Food_ID),

    CONSTRAINT FK_Claims_Receivers
    FOREIGN KEY (Receiver_ID)
    REFERENCES Receivers(Receiver_ID)
);
GO

--6 : Verify Tables
SELECT
    TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE';

SELECT * FROM INFORMATION_SCHEMA.TABLES;

SELECT
    (SELECT COUNT(*) FROM Providers) AS Providers_Count,
    (SELECT COUNT(*) FROM Receivers) AS Receivers_Count,
    (SELECT COUNT(*) FROM Food_Listings) AS FoodListings_Count,
    (SELECT COUNT(*) FROM Claims) AS Claims_Count;


/*=========================================
 SQL BUSINESS ANALYSIS QUERIES
=========================================*/

--Query 1: Number of Providers by Type--
SELECT
    Type,
    COUNT(*) AS Provider_Count
FROM Providers
GROUP BY Type
ORDER BY Provider_Count DESC;
--Supermarkets have the highest number of providers followed by Grocery Stores, Restaurants, and Catering Services.

--Query 2: Number of Receivers by Type--
SELECT
    Type,
    COUNT(*) AS Receiver_Count
FROM Receivers
GROUP BY Type
ORDER BY Receiver_Count DESC;
--NGOs represent the largest receiver category, indicating their major role in food redistribution.


--Query 3: Food Listings by Food Type--
SELECT
    Food_Type,
    COUNT(*) AS Total_Listings
FROM Food_Listings
GROUP BY Food_Type
ORDER BY Total_Listings DESC;
--Vegetarian, Vegan, and Non-Vegetarian food listings are distributed almost equally.

--Query 4: Food Listings by Meal Type--
SELECT
    Meal_Type,
    COUNT(*) AS Total_Listings
FROM Food_Listings
GROUP BY Meal_Type
ORDER BY Total_Listings DESC;
--Breakfast, Lunch, Dinner, and Snacks are evenly represented across food listings.

--Query 5: Total Quantity of Food Available--
SELECT
    SUM(Quantity) AS Total_Food_Quantity
FROM Food_Listings;
--This represents the total amount of food available for redistribution through the system.

--Query 6: Average Quantity per Listing--
SELECT
    AVG(CAST(Quantity AS FLOAT)) AS Average_Quantity
FROM Food_Listings;
--The average food quantity per listing is approximately 26 units(25.794).

--Query 7: Top 10 Providers by Quantity Donated--
SELECT TOP 10
    p.Name,
    SUM(f.Quantity) AS Total_Quantity
FROM Providers p
JOIN Food_Listings f
    ON p.Provider_ID = f.Provider_ID
GROUP BY p.Name
ORDER BY Total_Quantity DESC;
--A small number of providers contribute significantly larger food quantities than others.

--Query 8: Claim Status Distribution--
SELECT
    Status,
    COUNT(*) AS Total_Claims
FROM Claims
GROUP BY Status;
--Completed, Pending, and Cancelled claims are distributed relatively evenly.

--Query 9: Top Cities by Number of Providers--
SELECT TOP 10
    City,
    COUNT(*) AS Provider_Count
FROM Providers
GROUP BY City
ORDER BY Provider_Count DESC;
--Certain cities have a higher concentration of food providers, indicating stronger participation in the system.

--Query 10: Top Cities by Number of Receivers--
SELECT TOP 10
    City,
    COUNT(*) AS Receiver_Count
FROM Receivers
GROUP BY City
ORDER BY Receiver_Count DESC;
--Some cities have a larger demand for food redistribution services.

--Query 11: Top 10 Cities by Food Listings--
SELECT TOP 10
    Location,
    COUNT(*) AS Food_Listing_Count
FROM Food_Listings
GROUP BY Location
ORDER BY Food_Listing_Count DESC;
--New Carol and South Kathryn are the cities with the highest food donation activity.

--Query 12: Total Quantity Donated by Provider Type--
SELECT
    Provider_Type,
    SUM(Quantity) AS Total_Quantity
FROM Food_Listings
GROUP BY Provider_Type
ORDER BY Total_Quantity DESC;
--Shows Restaurant provider category contributes the largest quantity of food.

--Query 13: Average Quantity by Food Type--
SELECT
    Food_Type,
    AVG(CAST(Quantity AS FLOAT)) AS Average_Quantity
FROM Food_Listings
GROUP BY Food_Type
ORDER BY Average_Quantity DESC;
--Compares average donation quantities among Vegetarian, Vegan, and Non-Vegetarian food.Found that Vegan contributes more.

--Query 14: Average Quantity by Meal Type--
SELECT
    Meal_Type,
    AVG(CAST(Quantity AS FLOAT)) AS Average_Quantity
FROM Food_Listings
GROUP BY Meal_Type
ORDER BY Average_Quantity DESC;
--Identifies Snacks meal category is donated in larger quantities on average.

--Query 15: Food Type Most Frequently Claimed--
SELECT
    f.Food_Type,
    COUNT(*) AS Total_Claims
FROM Claims c
JOIN Food_Listings f
    ON c.Food_ID = f.Food_ID
GROUP BY f.Food_Type
ORDER BY Total_Claims DESC;
--Determined the most demanded food category is Vegetarian among receivers.

--Query 16: Meal Type Most Frequently Claimed--
SELECT
    f.Meal_Type,
    COUNT(*) AS Total_Claims
FROM Claims c
JOIN Food_Listings f
    ON c.Food_ID = f.Food_ID
GROUP BY f.Meal_Type
ORDER BY Total_Claims DESC;
--Shows Breakfast and Lunch meal categories are claimed most frequently.

--Query 17: Receiver Type Receiving Most Food
SELECT
    r.Type,
    COUNT(*) AS Total_Claims
FROM Claims c
JOIN Receivers r
    ON c.Receiver_ID = r.Receiver_ID
GROUP BY r.Type
ORDER BY Total_Claims DESC;
--Highlights NGO receiver category benefits most from the platform.

--Query 18: Claim Success Rate--
SELECT
    Status,
    COUNT(*) AS Total_Claims,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM Claims),
        2
    ) AS Percentage
FROM Claims
GROUP BY Status;
--Measures the distribution and success rate of food claims.Mostly the claims are completed.

--Query 19: Top 10 Receivers by Number of Claims--
SELECT TOP 10
    r.Name,
    COUNT(*) AS Total_Claims
FROM Claims c
JOIN Receivers r
    ON c.Receiver_ID = r.Receiver_ID
GROUP BY r.Name
ORDER BY Total_Claims DESC;
--Identifies Anthony Garcia,Matthew Webb,Scott Hunter,William Frederick as the most active receivers on the platform.

--Query 20: Provider Performance Analysis
SELECT TOP 10
    p.Name,
    COUNT(f.Food_ID) AS Total_Listings,
    SUM(f.Quantity) AS Total_Quantity
FROM Providers p
JOIN Food_Listings f
    ON p.Provider_ID = f.Provider_ID
GROUP BY p.Name
ORDER BY Total_Quantity DESC;
--Evaluates provider contribution based on both listing count and donated quantity.