-- ============================================
-- Employee Attrition & Workforce Retention Analytics
-- Database Creation and Table Setup
-- ============================================

-- Create the database (run this separately if needed)
-- CREATE DATABASE employee_db;

-- Connect to the database
-- \c employee_db;

-- Drop tables if they exist (in reverse dependency order)
DROP TABLE IF EXISTS fact_performance CASCADE;
DROP TABLE IF EXISTS dim_job_role CASCADE;
DROP TABLE IF EXISTS dim_department CASCADE;
DROP TABLE IF EXISTS dim_employee CASCADE;

-- ============================================
-- 1. dim_employee table
-- ============================================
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

-- ============================================
-- 2. dim_department table
-- ============================================
CREATE TABLE dim_department (
    department_id   SERIAL PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL
);

-- ============================================
-- 3. dim_job_role table
-- ============================================
CREATE TABLE dim_job_role (
    role_id   SERIAL PRIMARY KEY,
    job_role  VARCHAR(100) NOT NULL,
    job_level INTEGER NOT NULL
);

-- ============================================
-- 4. fact_performance table
-- ============================================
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
