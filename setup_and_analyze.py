import subprocess
import sys

# Install psycopg2 if not available
subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'psycopg2-binary'], 
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

import psycopg2
from psycopg2 import sql
import csv
import os

# Database connection parameters
DB_HOST = 'localhost'
DB_PORT = '5432'
DB_USER = 'postgres'
DB_PASSWORD = '12345678'
DB_NAME = 'employee_db'

BASE_DIR = r'c:\Users\user\Documents\DATA ANALYTICS\naeem'
DATA_DIR = os.path.join(BASE_DIR, 'project_data')

def create_database():
    """Create the employee_db database if it doesn't exist."""
    print("=" * 60)
    print("STEP 1: Creating Database 'employee_db'")
    print("=" * 60)
    conn = psycopg2.connect(
        host=DB_HOST, port=DB_PORT, user=DB_USER, 
        password=DB_PASSWORD, dbname='postgres'
    )
    conn.autocommit = True
    cur = conn.cursor()
    
    # Check if database exists
    cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,))
    if cur.fetchone():
        print(f"Database '{DB_NAME}' already exists. Dropping and recreating...")
        # Terminate active connections
        cur.execute(sql.SQL("""
            SELECT pg_terminate_backend(pg_stat_activity.pid)
            FROM pg_stat_activity
            WHERE pg_stat_activity.datname = %s AND pid <> pg_backend_pid()
        """), (DB_NAME,))
        cur.execute(sql.SQL("DROP DATABASE {}").format(sql.Identifier(DB_NAME)))
    
    cur.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(DB_NAME)))
    print(f"Database '{DB_NAME}' created successfully!\n")
    
    cur.close()
    conn.close()

def create_tables(conn):
    """Create all four tables."""
    print("=" * 60)
    print("STEP 2: Creating Tables")
    print("=" * 60)
    cur = conn.cursor()
    
    # Drop tables in reverse dependency order
    cur.execute("DROP TABLE IF EXISTS fact_performance CASCADE;")
    cur.execute("DROP TABLE IF EXISTS dim_job_role CASCADE;")
    cur.execute("DROP TABLE IF EXISTS dim_department CASCADE;")
    cur.execute("DROP TABLE IF EXISTS dim_employee CASCADE;")
    
    # Create dim_employee
    cur.execute("""
        CREATE TABLE dim_employee (
            employee_id        INTEGER PRIMARY KEY,
            age                INTEGER,
            age_group          VARCHAR(10),
            gender             VARCHAR(10),
            marital_status     VARCHAR(15),
            education          INTEGER,
            education_field    VARCHAR(50),
            education_label    VARCHAR(30),
            distance_from_home INTEGER,
            num_companies_worked INTEGER,
            total_working_years INTEGER
        );
    """)
    print("  ✓ dim_employee table created")
    
    # Create dim_department
    cur.execute("""
        CREATE TABLE dim_department (
            department_id   SERIAL PRIMARY KEY,
            department_name VARCHAR(100) NOT NULL
        );
    """)
    print("  ✓ dim_department table created")
    
    # Create dim_job_role
    cur.execute("""
        CREATE TABLE dim_job_role (
            role_id   SERIAL PRIMARY KEY,
            job_role  VARCHAR(100) NOT NULL,
            job_level INTEGER NOT NULL
        );
    """)
    print("  ✓ dim_job_role table created")
    
    # Create fact_performance
    cur.execute("""
        CREATE TABLE fact_performance (
            id                         SERIAL PRIMARY KEY,
            employee_id                INTEGER REFERENCES dim_employee(employee_id),
            department_id              INTEGER REFERENCES dim_department(department_id),
            role_id                    INTEGER REFERENCES dim_job_role(role_id),
            monthly_income             INTEGER,
            income_bracket             VARCHAR(20),
            daily_rate                 INTEGER,
            hourly_rate                INTEGER,
            monthly_rate               INTEGER,
            overtime                   VARCHAR(10),
            business_travel            VARCHAR(30),
            job_satisfaction           INTEGER,
            environment_satisfaction   INTEGER,
            work_life_balance          INTEGER,
            job_involvement            INTEGER,
            performance_rating         INTEGER,
            relationship_satisfaction  INTEGER,
            percent_salary_hike        INTEGER,
            stock_option_level         INTEGER,
            training_times_last_year   INTEGER,
            years_at_company           INTEGER,
            years_in_current_role      INTEGER,
            years_since_last_promotion INTEGER,
            years_with_curr_manager    INTEGER,
            tenure_category            VARCHAR(20),
            attrition                  INTEGER,
            attrition_label            VARCHAR(5)
        );
    """)
    print("  ✓ fact_performance table created")
    
    conn.commit()
    cur.close()
    print("All tables created successfully!\n")

def load_csv_data(conn):
    """Load CSV data into all four tables."""
    print("=" * 60)
    print("STEP 3: Loading CSV Data")
    print("=" * 60)
    cur = conn.cursor()
    
    # Load dim_employee
    filepath = os.path.join(DATA_DIR, 'dim_employee.csv')
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)  # skip header
        count = 0
        for row in reader:
            if len(row) >= 11 and row[0].strip():
                cur.execute("""
                    INSERT INTO dim_employee 
                    (employee_id, age, age_group, gender, marital_status, education,
                     education_field, education_label, distance_from_home, 
                     num_companies_worked, total_working_years)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, row[:11])
                count += 1
    conn.commit()
    print(f"  ✓ dim_employee: {count} rows loaded")
    
    # Load dim_department
    filepath = os.path.join(DATA_DIR, 'dim_department.csv')
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        count = 0
        for row in reader:
            if len(row) >= 2 and row[0].strip():
                cur.execute("""
                    INSERT INTO dim_department (department_id, department_name)
                    VALUES (%s, %s)
                """, row[:2])
                count += 1
    conn.commit()
    print(f"  ✓ dim_department: {count} rows loaded")
    
    # Load dim_job_role
    filepath = os.path.join(DATA_DIR, 'dim_job_role.csv')
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        count = 0
        for row in reader:
            if len(row) >= 3 and row[0].strip():
                cur.execute("""
                    INSERT INTO dim_job_role (role_id, job_role, job_level)
                    VALUES (%s, %s, %s)
                """, row[:3])
                count += 1
    conn.commit()
    print(f"  ✓ dim_job_role: {count} rows loaded")
    
    # Load fact_performance
    filepath = os.path.join(DATA_DIR, 'fact_performance.csv')
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        count = 0
        for row in reader:
            if len(row) >= 27 and row[0].strip():
                cur.execute("""
                    INSERT INTO fact_performance 
                    (id, employee_id, department_id, role_id, monthly_income,
                     income_bracket, daily_rate, hourly_rate, monthly_rate,
                     overtime, business_travel, job_satisfaction,
                     environment_satisfaction, work_life_balance, job_involvement,
                     performance_rating, relationship_satisfaction,
                     percent_salary_hike, stock_option_level, training_times_last_year,
                     years_at_company, years_in_current_role,
                     years_since_last_promotion, years_with_curr_manager,
                     tenure_category, attrition, attrition_label)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """, row[:27])
                count += 1
    conn.commit()
    print(f"  ✓ fact_performance: {count} rows loaded")
    
    cur.close()
    print("All CSV data loaded successfully!\n")

def run_analytical_queries(conn):
    """Run all 20 analytical queries and display results."""
    cur = conn.cursor()
    
    print("=" * 60)
    print("STEP 4: Running 20 Analytical Queries")
    print("=" * 60)
    
    queries = [
        {
            "num": 1,
            "title": "Employee records for single employees",
            "sql": "SELECT * FROM dim_employee WHERE marital_status = 'Single' LIMIT 10;",
            "note": "(Showing first 10 rows)"
        },
        {
            "num": 2,
            "title": "Performance records for employees earning over $10,000/month who work overtime",
            "sql": "SELECT id, employee_id, monthly_income, overtime FROM fact_performance WHERE monthly_income > 10000 AND overtime = 'Yes' LIMIT 10;",
            "note": "(Showing first 10 rows)"
        },
        {
            "num": 3,
            "title": "Total headcount of employees",
            "sql": "SELECT COUNT(*) AS total_headcount FROM dim_employee;"
        },
        {
            "num": 4,
            "title": "Average monthly income of all employees",
            "sql": "SELECT ROUND(AVG(monthly_income), 2) AS avg_monthly_income FROM fact_performance;"
        },
        {
            "num": 5,
            "title": "List of unique employee education fields",
            "sql": "SELECT DISTINCT education_field FROM dim_employee ORDER BY education_field;"
        },
        {
            "num": 6,
            "title": "Maximum and minimum salary hikes recorded",
            "sql": "SELECT MAX(percent_salary_hike) AS max_salary_hike, MIN(percent_salary_hike) AS min_salary_hike FROM fact_performance;"
        },
        {
            "num": 7,
            "title": "Total headcount grouped by attrition status",
            "sql": "SELECT attrition_label AS attrition_status, COUNT(*) AS headcount FROM fact_performance GROUP BY attrition_label ORDER BY attrition_label;"
        },
        {
            "num": 8,
            "title": "Headcount distribution across departments",
            "sql": """SELECT d.department_name, COUNT(*) AS headcount 
                      FROM fact_performance fp 
                      JOIN dim_department d ON fp.department_id = d.department_id 
                      GROUP BY d.department_name ORDER BY headcount DESC;"""
        },
        {
            "num": 9,
            "title": "Average job satisfaction score by job role",
            "sql": """SELECT jr.job_role, ROUND(AVG(fp.job_satisfaction), 2) AS avg_job_satisfaction 
                      FROM fact_performance fp 
                      JOIN dim_job_role jr ON fp.role_id = jr.role_id 
                      GROUP BY jr.job_role ORDER BY avg_job_satisfaction DESC;"""
        },
        {
            "num": 10,
            "title": "Job roles with average monthly income exceeding $5,000",
            "sql": """SELECT jr.job_role, ROUND(AVG(fp.monthly_income), 2) AS avg_monthly_income 
                      FROM fact_performance fp 
                      JOIN dim_job_role jr ON fp.role_id = jr.role_id 
                      GROUP BY jr.job_role 
                      HAVING AVG(fp.monthly_income) > 5000 
                      ORDER BY avg_monthly_income DESC;"""
        },
        {
            "num": 11,
            "title": "Employee education fields in uppercase",
            "sql": "SELECT employee_id, UPPER(education_field) AS education_field_upper FROM dim_employee LIMIT 10;",
            "note": "(Showing first 10 rows)"
        },
        {
            "num": 12,
            "title": "Employee profile: gender and marital status combined",
            "sql": "SELECT employee_id, CONCAT(gender, ' - ', marital_status) AS gender_marital_profile FROM dim_employee LIMIT 10;",
            "note": "(Showing first 10 rows)"
        },
        {
            "num": 13,
            "title": "First 3 characters of employee tenure categories",
            "sql": "SELECT DISTINCT tenure_category, LEFT(tenure_category, 3) AS tenure_short FROM fact_performance ORDER BY tenure_category;"
        },
        {
            "num": 14,
            "title": "Position of character 'e' in income bracket strings",
            "sql": "SELECT DISTINCT income_bracket, POSITION('e' IN income_bracket) AS position_of_e FROM fact_performance ORDER BY income_bracket;"
        },
        {
            "num": 15,
            "title": "Travel records with 'Travel_Rarely' replaced by 'Rarely'",
            "sql": """SELECT id, employee_id, business_travel, 
                      REPLACE(business_travel, 'Travel_Rarely', 'Rarely') AS updated_travel 
                      FROM fact_performance WHERE business_travel = 'Travel_Rarely' LIMIT 10;""",
            "note": "(Showing first 10 rows)"
        },
        {
            "num": 16,
            "title": "Employees with education in Life Sciences or related fields (LIKE)",
            "sql": """SELECT employee_id, education_field FROM dim_employee 
                      WHERE education_field LIKE '%Life Sciences%' OR education_field LIKE '%Medical%' 
                      LIMIT 10;""",
            "note": "(Showing first 10 rows)"
        },
        {
            "num": 17,
            "title": "Performance records for employees with doctoral degree (subquery)",
            "sql": """SELECT fp.id, fp.employee_id, fp.monthly_income, fp.job_satisfaction 
                      FROM fact_performance fp 
                      WHERE fp.employee_id IN (
                          SELECT employee_id FROM dim_employee WHERE education_label = 'Doctor'
                      ) LIMIT 10;""",
            "note": "(Showing first 10 rows)"
        },
        {
            "num": 18,
            "title": "Employee ID, department name, job role, and monthly income (JOIN)",
            "sql": """SELECT fp.employee_id, d.department_name, jr.job_role, fp.monthly_income 
                      FROM fact_performance fp 
                      JOIN dim_department d ON fp.department_id = d.department_id 
                      JOIN dim_job_role jr ON fp.role_id = jr.role_id 
                      ORDER BY fp.employee_id LIMIT 10;""",
            "note": "(Showing first 10 rows)"
        },
        {
            "num": 19,
            "title": "Total attrition count by job role and gender",
            "sql": """SELECT jr.job_role, e.gender, SUM(fp.attrition) AS attrition_count 
                      FROM fact_performance fp 
                      JOIN dim_job_role jr ON fp.role_id = jr.role_id 
                      JOIN dim_employee e ON fp.employee_id = e.employee_id 
                      WHERE fp.attrition = 1 
                      GROUP BY jr.job_role, e.gender 
                      ORDER BY attrition_count DESC;"""
        },
        {
            "num": 20,
            "title": "Employees with tenure longer than company average (CTE)",
            "sql": """WITH avg_tenure AS (
                          SELECT AVG(years_at_company) AS avg_years FROM fact_performance
                      )
                      SELECT fp.employee_id, e.age, e.gender, fp.years_at_company, 
                             ROUND(at.avg_years, 2) AS company_avg_tenure 
                      FROM fact_performance fp 
                      JOIN dim_employee e ON fp.employee_id = e.employee_id 
                      CROSS JOIN avg_tenure at 
                      WHERE fp.years_at_company > at.avg_years 
                      ORDER BY fp.years_at_company DESC LIMIT 10;""",
            "note": "(Showing first 10 rows)"
        }
    ]
    
    for q in queries:
        print(f"\n{'─' * 60}")
        print(f"Q{q['num']}: {q['title']}")
        if 'note' in q:
            print(f"    {q['note']}")
        print('─' * 60)
        
        cur.execute(q['sql'])
        columns = [desc[0] for desc in cur.description]
        rows = cur.fetchall()
        
        # Print column headers
        header_fmt = " | ".join(f"{col:>20}" for col in columns)
        print(header_fmt)
        print("-" * len(header_fmt))
        
        # Print rows
        for row in rows:
            row_fmt = " | ".join(f"{str(val):>20}" for val in row)
            print(row_fmt)
        
        print(f"\n→ {len(rows)} row(s) returned")
    
    cur.close()

def main():
    print("\n" + "=" * 60)
    print("  EMPLOYEE ATTRITION & WORKFORCE RETENTION ANALYTICS")
    print("  Database Setup & Analysis Script")
    print("=" * 60 + "\n")
    
    # Step 1: Create the database
    create_database()
    
    # Step 2-3: Connect to employee_db, create tables, load data
    conn = psycopg2.connect(
        host=DB_HOST, port=DB_PORT, user=DB_USER, 
        password=DB_PASSWORD, dbname=DB_NAME
    )
    conn.autocommit = False
    
    try:
        create_tables(conn)
        load_csv_data(conn)
        run_analytical_queries(conn)
        
        print("\n" + "=" * 60)
        print("  ALL TASKS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print(f"\n  Database: {DB_NAME}")
        print(f"  Host: {DB_HOST}:{DB_PORT}")
        print(f"  Tables: dim_employee, dim_department, dim_job_role, fact_performance")
        print(f"  Queries executed: 20/20")
        print("=" * 60 + "\n")
        
    except Exception as e:
        conn.rollback()
        print(f"\n✗ ERROR: {e}")
        raise
    finally:
        conn.close()

if __name__ == '__main__':
    main()
