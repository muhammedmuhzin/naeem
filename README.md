# Employee Attrition & Workforce Retention Analytics

## Project Overview

This project analyzes employee demographics, department details, job levels, and satisfaction scores to identify key factors contributing to workforce attrition. It uses PostgreSQL for data storage and SQL for analytical queries.

## Database Schema

The database `employee_db` contains 4 tables:

| Table | Description |
|-------|-------------|
| `dim_employee` | Employee demographic information (age, gender, education, etc.) |
| `dim_department` | Department reference data |
| `dim_job_role` | Job role and level reference data |
| `fact_performance` | Performance metrics, income, satisfaction scores, and attrition data |

### Entity-Relationship Diagram

```
dim_employee (employee_id PK)
    |
    | 1───M
    |
fact_performance (id PK, employee_id FK, department_id FK, role_id FK)
    |               |
    | M───1          | M───1
    |               |
dim_department    dim_job_role
(department_id PK) (role_id PK)
```

## Files

| File | Description |
|------|-------------|
| `create_tables.sql` | SQL DDL statements for creating all database tables |
| `queries.sql` | 20 analytical SQL queries for the project report |
| `setup_and_analyze.py` | Python script to automate database setup and run all queries |
| `project_data/` | Directory containing all CSV data files |
| `Student_4_HR_Project_Guide.pdf` | Project guide document |

## Setup Instructions

### Prerequisites
- PostgreSQL server running on `localhost:5432`
- Python 3.x with `psycopg2-binary` package

### Option 1: Automated Setup (Python)
```bash
python setup_and_analyze.py
```
This will create the database, tables, load CSV data, and run all 20 analytical queries.

### Option 2: Manual Setup (pgAdmin)
1. Create a new database named `employee_db`
2. Run `create_tables.sql` to create tables
3. Import CSV files from `project_data/` in this order:
   - `dim_employee.csv`
   - `dim_department.csv`
   - `dim_job_role.csv`
   - `fact_performance.csv`
4. Run queries from `queries.sql`

## Analytical Tasks (20 Queries)

1. Employee records for single employees
2. Performance records for high-income overtime workers
3. Total employee headcount
4. Average monthly income
5. Unique education fields
6. Max/Min salary hikes
7. Headcount by attrition status
8. Headcount by department
9. Average job satisfaction by role
10. Job roles with avg income > $5,000
11. Education fields in uppercase (UPPER)
12. Gender-marital status profile (CONCAT)
13. Tenure category abbreviation (LEFT)
14. Character position in income bracket (POSITION)
15. Business travel label replacement (REPLACE)
16. Life Sciences / Medical employees (LIKE)
17. Doctoral degree employees (Subquery)
18. Full employee details (Multi-table JOIN)
19. Attrition by job role and gender (GROUP BY + JOIN)
20. Above-average tenure employees (CTE)
