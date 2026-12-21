# EGeneral Store – Database Management System

## Project Overview

EGeneral Store is a relational database management system developed using MySQL 8.0. It is designed to manage the daily operations of a general store, including customers, products, suppliers, inventory, orders, payments, and promotional offers.

The project demonstrates database design, relationships, constraints, automation using triggers, stored procedures, views, and analytical SQL queries.

## Technologies Used

- MySQL 8.0
- SQL
- MySQL Command Line

## Database Structure

The database consists of 9 tables:

1. Categories
2. Customers
3. Products
4. Suppliers
5. Inventory
6. Orders
7. Order_Details
8. Payments
9. Offers

## Key Features

- Customer and product management
- Supplier and inventory management
- Order and payment management
- Automatic stock updates after sales
- Stock availability validation
- Automatic inventory updates
- Order summary reporting
- Analytical queries for business insights

## Database Concepts Implemented

### 1. Triggers
- `update_stock_after_sale`
- `check_stock_before_sale`
- `update_stock_after_inventory`

### 2. View
- `order_summary`

### 3. Stored Procedure
- `place_order`

### 4. Indexes
Indexes are implemented on foreign key columns to improve query performance.

### 5. Analytical Queries
- Best-selling product
- Total revenue
- Low-stock alert
- Customer loyalty ranking
- Expiring and expired products

## Project Folder Structure

```text
EGeneral-Store/
│
├── database/
│   └── egeneral_store.sql
│
├── documentation/
│   └── Egeneral_store_Documentation.docx
│
├── screenshots/
│
├── README.md
└── .gitignore
```

## How to Run the Project

1. Install MySQL 8.0.
2. Clone this repository:

```bash
git clone https://github.com/suhanisingh77/EGeneral-Store.git
```

3. Navigate to the project directory:

```bash
cd EGeneral-Store
```

4. Import the database:

```bash
sudo mysql < database/egeneral_store.sql
```

5. Verify the database:

```sql
USE EGeneral_store;
SHOW TABLES;
```

## Documentation

Detailed project documentation, including the database schema, ER diagram, triggers, stored procedure, view, indexes, and analytical queries, is available in the `documentation` folder.

## Author

**Suhani Singh**

BCA Student | Aspiring Software Developer