# 🍱 Local Food Wastage Management System

## Project Overview

The Local Food Wastage Management System is a data-driven platform designed to reduce food waste by connecting food providers with food receivers.

The system enables restaurants, supermarkets, grocery stores, and catering services to list surplus food while NGOs, charities, shelters, and individuals can claim available food.

The project integrates Python, SQL Server, and Streamlit to provide data management, analysis, visualization, and CRUD operations.

---

## Problem Statement

Food wastage is a major global issue. Large quantities of edible food are discarded daily while many people face food insecurity.

This project aims to:

* Reduce food wastage
* Improve food redistribution
* Connect providers and receivers
* Provide analytical insights using SQL and Python
* Build an interactive Streamlit application

---

## Technology Stack

### Programming Language

* Python

### Database

* Microsoft SQL Server

### Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* PyODBC
* SQLAlchemy
* Plotly
* Streamlit

### Tools

* VS Code
* SQL Server Management Studio (SSMS)
* Jupyter Notebook

---

## Project Architecture

CSV Datasets
↓
Data Understanding
↓
Exploratory Data Analysis
↓
SQL Database Design
↓
Data Import using Python
↓
SQL Business Analysis
↓
Streamlit Dashboard
↓
CRUD Operations

---

## Datasets Used

### Providers Dataset

Contains details of food providers.

Columns:

* Provider_ID
* Name
* Type
* Address
* City
* Contact

### Receivers Dataset

Contains details of food receivers.

Columns:

* Receiver_ID
* Name
* Type
* City
* Contact

### Food Listings Dataset

Contains available food items.

Columns:

* Food_ID
* Food_Name
* Quantity
* Expiry_Date
* Provider_ID
* Provider_Type
* Location
* Food_Type
* Meal_Type

### Claims Dataset

Contains food claim records.

Columns:

* Claim_ID
* Food_ID
* Receiver_ID
* Status
* Timestamp

---

## Database Design

### Tables

1. Providers
2. Receivers
3. Food_Listings
4. Claims

### Relationships

* Food_Listings.Provider_ID → Providers.Provider_ID
* Claims.Food_ID → Food_Listings.Food_ID
* Claims.Receiver_ID → Receivers.Receiver_ID

---

## Exploratory Data Analysis (EDA)

Performed:

* Provider Type Distribution
* Receiver Type Distribution
* Food Type Distribution
* Meal Type Distribution
* Quantity Distribution
* Top Cities by Food Listings
* Claim Status Distribution
* Top Providers Analysis

---

## Key Findings

### Provider Analysis

* Supermarket providers: 262 (Highest)

### Receiver Analysis

* NGO receivers: 274 (Highest)

### Food Analysis

* Vegetarian food listings: 336 (Highest)

### Claims Analysis

* Completed Claims: 339
* Cancelled Claims: 336
* Pending Claims: 325

### Overall Metrics

* Total Food Quantity: 25,794
* Average Quantity Per Listing: 25.79

---

## SQL Business Analysis

Implemented 20 SQL queries including:

* Provider Analysis
* Receiver Analysis
* Food Availability Analysis
* Claim Analysis
* Demand Analysis
* Provider Performance Analysis

---

## Streamlit Features

### Dashboard Pages

#### Home

* KPI Overview
* Project Summary

#### Food Listings

* Food Listing Filters
* Search Functionality
* CSV Download

#### Provider & Receiver Analysis

* Provider Distribution
* Receiver Distribution
* Top Providers Analysis

#### Claims Analysis

* Claim Status Distribution
* Food Type Claims
* Meal Type Claims
* Receiver Analysis

#### SQL Query Explorer

* View all 20 SQL Queries
* Execute and display results

#### CRUD Operations

* Create Food Listings
* Read Food Listings
* Update Food Quantity
* Delete Food Listings

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd LocalFoodMngmntSystem
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit Application

```bash
cd streamlit_app
streamlit run app.py
```

---

## Project Outcomes

* Developed a SQL-based food redistribution platform.
* Implemented ETL pipeline using Python.
* Performed EDA and SQL analysis.
* Built an interactive Streamlit dashboard.
* Implemented complete CRUD functionality.
* Generated actionable insights for food waste reduction.

---

## Author

Ravali
