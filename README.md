# Department Store Management System

A Python-based desktop application built using **Tkinter** and **MySQL** for managing products, stock, and customer data in a department store.

This project was developed during my Class 12 studies as a practical learning project to understand:
- GUI development with Python
- Database connectivity using MySQL
- CRUD operations
- Inventory and sales management concepts

---

# Features

## Login System
- Secure login window for admin access
- Username and password authentication using MySQL database

## Product Management
- Add new products
- View all products
- Search products by ID or name
- Edit product details
- Manage product pricing

## Inventory Management
- Store product stock details
- Maintain stock records with dates
- Track available inventory

## Sales Management
- Record product sales
- Store customer and billing information
- Maintain sales history

## Customer Management
- VIP customer database
- Store customer contact and email details

## GUI Interface
- Built completely using Python Tkinter
- Menu-driven desktop application
- Multiple interactive windows and forms

---

# Technologies Used

- **Python**
- **Tkinter** (GUI)
- **MySQL**
- **mysql-connector-python**

---

# Project Structure

```bash
project/
│
├── first_run.py        # Creates database and required tables
├── menu_window.py      # Main application GUI
├── username.txt
├── addicon.ico
└── images/
    ├── login.png
    ├── lock.png
    ├── menu_image.png
    └── ...
```

---

# Database Setup

The project automatically creates the required database and tables using `first_run.py`.

Database Name:

```sql
department_store
```

Main Tables:
- `passwd`
- `product_info`
- `product_stock`
- `sales`
- `VIP_custmer`

---

# Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/department-store-management.git
cd department-store-management
```

## 2. Install Required Package

```bash
pip install mysql-connector-python
```

## 3. Setup MySQL

Make sure MySQL Server is installed and running.

Update MySQL credentials inside the Python files if needed:

```python
host="localhost"
user="root"
passwd="admin"
```

---

# Running the Project

## Step 1: Create Database

```bash
python first_run.py
```

## Step 2: Start Application

```bash
python menu_window.py
```

---

# Default Login Credentials

```text
Username: admin
Password: 1235
```

---

# Learning Outcomes

Through this project, I learned:
- Python GUI programming
- Connecting Python with MySQL
- Database design basics
- Event-driven programming
- CRUD operations
- Structuring a desktop application

---

# Future Improvements

- Add billing system
- Generate PDF invoices
- Improve UI design
- Add barcode support
- Add user roles and permissions
- Create analytics dashboard

---

# Screenshots

You can add screenshots of:
- Login Window
- Main Menu
- Product Management Window
- Sales Window

---

# Author

**Jatin Kushwaha**

Python + MySQL Project

---

# License

This project is created for educational and learning purposes.

