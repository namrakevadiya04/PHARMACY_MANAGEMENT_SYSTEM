# Pharmacy Management System (Python)

A simple console-based Pharmacy Management System written in Python.  
It manages medicines, sales, and users with two roles: **Owner** and **User**, using in-memory dictionaries (no database). :contentReference[oaicite:0]{index=0}

---

## 📌 Project Overview

This project simulates a basic pharmacy shop:

- **Owner** can manage medicines (add, update, delete), view available/sold data, and see customers’ purchase histories.
- **User** can register, log in, search and buy medicines, and get a **bill text file** generated for their purchases.
- Data is stored in Python **dictionaries** during runtime, and simple **bar charts** are used to visualize available and sold medicines.

---

## 🧩 Features

### 👨‍💼 Owner Module
- Owner **Sign Up / Login** (with username & password).
- **Add Medicine**  
  - Adds new medicines or updates quantity if already present.
  - Validates price and quantity (no negative values).
- **Update Medicine**  
  - Modify existing medicine quantity and price.
- **Delete Medicine**
- **View Medicines**  
  - Lists all available medicines with quantity and price.
- **Plot Available Medicines**  
  - Bar chart of all medicines vs their available quantity.
- **Plot Sold Medicines**  
  - Bar chart of sold medicines vs quantity sold.
- **View All Purchase History**  
  - See every user’s purchase history and total amount spent.

### 🧑‍💻 User Module
- User **Sign Up / Login** (with username & password).
- **View Medicines**  
  - See all available medicines.
- **Search Medicine**  
  - Case-insensitive search by name.
- **Buy Medicine**
  - Select medicines and quantity.
  - Stock validation (no over-buying).
  - Calculates total amount.
  - Asks for final confirmation.
  - Updates stock & sold data after purchase.
  - Saves a **bill file**: `<username>.txt`.
- **View Purchase History**
  - View own previous purchases and total spent.

### 🧮 Internal Logic & Data
- `Pharmacy` base class:
  - `medicines` – stores name, quantity, price.
  - `sold_medicines` – stores sold quantities.
  - `sales_data` – stores purchase history per user.
  - `owner_credentials`, `user_credentials` – login data.
- `Owner` and `User` classes inherit from `Pharmacy`.
- Shared dictionaries ensure both roles see the same data.

---

## 🛠️ Tech Stack

- **Language**: Python 3
- **Libraries**:
  - `matplotlib` – for bar charts.
  - `numpy` – for simple numeric operations.

---

## 📂 Project Structure

Single main file:

```text
pharmacy.py
