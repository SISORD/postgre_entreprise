
# Enterprise Transaction Analytics Database

## 1. Project Overview

Enterprise Transaction Analytics Database is a data engineering and SQL analytics project that simulates the transactional system of a financial institution.

The project focuses on designing a relational database, generating synthetic financial data, performing analytical SQL queries, and optimizing database performance.

It aims to transform raw transactional data into meaningful business insights.

## 2. Business Context

A financial institution manages customers, bank accounts, branches, and financial transactions.

The Data Engineering team is responsible for organizing this data and enabling business analysts to investigate:

- Customer transaction behavior.
- Monthly transaction activity.
- Revenue generated from transaction fees.
- Branch performance.
- Transaction success and failure rates.
- Customer activity trends.

## 3. Project Objectives

- Design a relational database using PostgreSQL.
- Define primary keys, foreign keys, and integrity constraints.
- Generate realistic synthetic financial data using Python.
- Load at least 100,000 transactions into PostgreSQL.
- Perform 20 analytical SQL queries.
- Apply SQL Window Functions.
- Improve query performance using indexes.
- Compare database performance before and after optimization.
- Document the database architecture and analytical results.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| PostgreSQL | Relational Database Management System |
| SQL | Data querying and analysis |
| Python | Synthetic data generation |
| Faker | Realistic synthetic data |
| Pandas | Data manipulation |
| Psycopg2 | Python-PostgreSQL connection |
| DBeaver | Database management and SQL execution |
| Git & GitHub | Version control |

## 5. Database Architecture

The database contains four main tables:

### Customers
Stores customer information.

- customer_id (Primary Key)
- name
- city
- registration_date

### Branches
Stores bank branch information.

- branch_id (Primary Key)
- branch_name
- city

### Accounts
Stores customer bank accounts.

- account_id (Primary Key)
- customer_id (Foreign Key)
- branch_id (Foreign Key)
- account_type
- balance
- created_at

### Transactions
Stores financial transaction records.

- transaction_id (Primary Key)
- account_id (Foreign Key)
- amount
- fee_amount
- transaction_date
- status
- transaction_type

### Entity Relationship Diagram

![Database Diagram](docs/database_diagram.png)

## 6. Dataset Description

The project uses synthetically generated financial data.

| Entity | Number of Records |
|---|---:|
| Branches | 30 |
| Customers | 1,000 |
| Accounts | 3,000 |
| Transactions | 100,000 |

Transaction data covers the period from January 2024 to December 2025.

The dataset is generated using Python and Faker.

**Note:** All data is synthetic and does not represent real customers or financial transactions.

## 7. Project Structure

```text
enterprise-transaction-analytics/
│
├── data/
│   ├── branches.csv
│   ├── customers.csv
│   ├── accounts.csv
│   └── generated_transactions.csv
│
├── sql/
│   ├── schema.sql
│   ├── indexes.sql
│   ├── analytics.sql
│   └── optimization.sql
│
├── scripts/
│   ├── generate_data.py
│   └── load_data.py
│
├── docs/
│   ├── database_diagram.png
│   └── performance_analysis.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 8. Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or higher
- PostgreSQL
- DBeaver or pgAdmin
- Git

### Step 1: Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL

cd enterprise-transaction-analytics
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Create the Database

Connect to PostgreSQL and execute:

```sql
CREATE DATABASE enterprise_analytics;
```

### Step 5: Create the Database Schema

Connect to the `enterprise_analytics` database and execute:

```text
sql/schema.sql
```

### Step 6: Generate Synthetic Data

Run:

```bash
python scripts/generate_data.py
```

The generated CSV files will be stored in the `data/` directory.

### Step 7: Import Data into PostgreSQL

Import the CSV files into their corresponding tables in this order:

1. branches
2. customers
3. accounts
4. transactions

Use DBeaver's CSV import functionality.

### Step 8: Verify Data

Execute:

```sql
SELECT COUNT(*) FROM customers;
SELECT COUNT(*) FROM branches;
SELECT COUNT(*) FROM accounts;
SELECT COUNT(*) FROM transactions;
```

## 9. SQL Analytics

The project includes 20 analytical SQL queries covering:

### Basic Analytics
- Top 10 customers by transaction volume.
- Transaction distribution by city.
- Average transaction amount.
- Monthly transaction fee revenue.
- Customers without transactions.

### Aggregations and Joins
- Transaction volume by account type.
- Revenue by branch.
- Transaction failure rate.
- Accounts with more than 100 transactions.
- Average account balance.

### Window Functions
- Latest transaction per customer.
- Customer ranking.
- Cumulative daily revenue.
- Month-over-month revenue comparison.
- Customer transaction activity trends.

### Advanced Analytics
- Top 3 customers per city.
- Moving averages.
- Inactive customers.
- Unusually large transactions.
- Monthly transaction success rate.

## 10. Database Optimization

Database performance is evaluated using PostgreSQL's EXPLAIN ANALYZE.

The optimization process includes:

- Measuring query execution time before indexing.
- Creating indexes on frequently queried columns.
- Updating database statistics using ANALYZE.
- Measuring query execution time after indexing.
- Comparing execution plans and performance.

Detailed results are available in:

`docs/performance_analysis.md`

## 11. Key SQL Concepts

The project demonstrates practical usage of:

- Primary Keys and Foreign Keys.
- Database constraints.
- INNER JOIN and LEFT JOIN.
- GROUP BY and HAVING.
- Common Table Expressions (CTEs).
- Subqueries.
- Window Functions.
- ROW_NUMBER(), RANK(), DENSE_RANK().
- LAG() and LEAD().
- Aggregate functions.
- Indexing and query optimization.

## 12. Future Improvements

Potential extensions include:

- Automating data ingestion using Apache Airflow.
- Building an ETL pipeline.
- Implementing a Data Warehouse using a Star Schema.
- Creating analytical dashboards using Power BI.
- Introducing incremental data loading.
- Adding automated data quality checks.

## 13. Author

**Yassine Ben Mesbah**

Data Science and Engineering Student

Interested in Data Engineering, Data Science, and Machine Learning.

---

*This project is developed for educational purposes.*
