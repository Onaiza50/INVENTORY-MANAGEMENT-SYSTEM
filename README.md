# Inventory Management System

A simple desktop inventory management application built with Python, Tkinter, and MySQL.

## Overview

This project provides a GUI-based inventory system for managing:
- Products
- Suppliers
- Sales recording
- Sales reports
- Low stock alerts

The application uses a MySQL database for persistence and is launched from `main.py`.

## Features

- Dashboard navigation for core screens
- Product management with add, update, delete, and low stock notification
- Supplier management with add and delete
- Sales recording with stock decrement and total calculation
- Sales report view with product names, quantities, totals, and timestamps
- Simple password-based access control for each section

## Installation

1. Install Python 3.8+.
2. Install MySQL server and create a database server locally.
3. Install required Python dependency:

```bash
pip install mysql-connector-python
```

> `tkinter` is typically included with standard Python installations on Windows.

## Database Setup

1. Create the database schema using `db/schema.sql`.
2. By default, the app connects using the credentials in `db/connection.py`:

```python
host="localhost"
user="root"
password="Onaiza87@"
database="inventory_db"
```

3. Adjust the connection values in `db/connection.py` if your MySQL configuration differs.

## Running the App

From the project root:

```bash
python main.py
```

This launches the Tkinter dashboard. Navigate to any page, enter the page password, and manage inventory.

## Authentication

Access to each page requires a password generated from the page name:

- Products → `products123`
- Suppliers → `suppliers123`
- Record Sale → `recordsale123`
- Sales Report → `salesreport123`

## Project Structure

- `main.py` - Application entry point
- `db/connection.py` - MySQL connection helper
- `db/schema.sql` - Database schema and table definitions
- `models/` - Data access functions for products, suppliers, and sales
- `utils/` - Helper utilities for authentication and alerts
- `views/` - Tkinter UI screens for dashboard, products, suppliers, sales, and reports

### Key files

- `views/dashboard.py` - Main dashboard UI and menu launcher
- `views/products_view.py` - Product CRUD screen
- `views/suppliers_view.py` - Supplier CRUD screen
- `views/sales_view.py` - Record sales and update stock
- `views/sales_report_view.py` - Display sales history

## Notes

- The current database credentials are hardcoded. Change them before using the app in a production environment.
- The app assumes the `inventory_db` database exists and is accessible from the configured MySQL server.
- The sales module updates product stock automatically when a sale is recorded.

## Helpful Commands

```bash
python main.py
```

If you need to recreate the database:

```bash
mysql -u root -p < db/schema.sql
```

---

Enjoy managing your inventory with this simple Python desktop app."# INVENTORY-MANAGEMENT-SYSTEM" 
