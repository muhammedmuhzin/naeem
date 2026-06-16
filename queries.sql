-- ============================================
-- Employee Attrition & Workforce Retention Analytics
-- 20 SQL Analytical Queries
-- ============================================

-- ============================================
-- Q1: Employee records for single employees.
-- ============================================
SELECT *
FROM dim_employee
WHERE marital_status = 'Single';

-- ============================================
-- Q2: Performance records for employees earning
--     over $10,000/month who work overtime.
-- ============================================
SELECT *
FROM fact_performance
WHERE monthly_income > 10000
  AND overtime = 'Yes';

-- ============================================
-- Q3: Total headcount of employees.
-- ============================================
SELECT COUNT(*) AS total_headcount
FROM dim_employee;

-- ============================================
-- Q4: Average monthly income of all employees.
-- ============================================
SELECT ROUND(AVG(monthly_income), 2) AS avg_monthly_income
FROM fact_performance;

-- ============================================
-- Q5: List of unique employee education fields.
-- ============================================
SELECT DISTINCT education_field
FROM dim_employee
ORDER BY education_field;

-- ============================================
-- Q6: Maximum and minimum salary hikes recorded.
-- ============================================
SELECT 
    MAX(percent_salary_hike) AS max_salary_hike,
    MIN(percent_salary_hike) AS min_salary_hike
FROM fact_performance;

-- ============================================
-- Q7: Total headcount grouped by attrition status.
-- ============================================
SELECT 
    attrition_label AS attrition_status,
    COUNT(*) AS headcount
FROM fact_performance
GROUP BY attrition_label
ORDER BY attrition_label;

-- ============================================
-- Q8: Headcount distribution across departments.
-- ============================================
SELECT 
    d.department_name,
    COUNT(*) AS headcount
FROM fact_performance fp
JOIN dim_department d ON fp.department_id = d.department_id
GROUP BY d.department_name
ORDER BY headcount DESC;

-- ============================================
-- Q9: Average job satisfaction score by job role.
-- ============================================
SELECT 
    jr.job_role,
    ROUND(AVG(fp.job_satisfaction), 2) AS avg_job_satisfaction
FROM fact_performance fp
JOIN dim_job_role jr ON fp.role_id = jr.role_id
GROUP BY jr.job_role
ORDER BY avg_job_satisfaction DESC;

-- ============================================
-- Q10: Job roles with an average monthly income
--      exceeding $5,000.
-- ============================================
SELECT 
    jr.job_role,
    ROUND(AVG(fp.monthly_income), 2) AS avg_monthly_income
FROM fact_performance fp
JOIN dim_job_role jr ON fp.role_id = jr.role_id
GROUP BY jr.job_role
HAVING AVG(fp.monthly_income) > 5000
ORDER BY avg_monthly_income DESC;

-- ============================================
-- Q11: Employee education fields in uppercase.
-- ============================================
SELECT 
    employee_id,
    UPPER(education_field) AS education_field_upper
FROM dim_employee;

-- ============================================
-- Q12: Employee profile showing gender and marital
--      status combined (e.g., 'Male - Married').
-- ============================================
SELECT 
    employee_id,
    CONCAT(gender, ' - ', marital_status) AS gender_marital_profile
FROM dim_employee;

-- ============================================
-- Q13: First 3 characters of employee tenure categories.
-- ============================================
SELECT DISTINCT
    tenure_category,
    LEFT(tenure_category, 3) AS tenure_short
FROM fact_performance
ORDER BY tenure_category;

-- ============================================
-- Q14: Position of the character 'e' in the
--      income bracket strings.
-- ============================================
SELECT DISTINCT
    income_bracket,
    POSITION('e' IN income_bracket) AS position_of_e
FROM fact_performance
ORDER BY income_bracket;

-- ============================================
-- Q15: Travel records with 'Travel_Rarely'
--      replaced by 'Rarely'.
-- ============================================
SELECT 
    id,
    employee_id,
    business_travel,
    REPLACE(business_travel, 'Travel_Rarely', 'Rarely') AS updated_travel
FROM fact_performance
WHERE business_travel = 'Travel_Rarely';

-- ============================================
-- Q16: Employees with education in Life Sciences
--      or related fields (using LIKE).
-- ============================================
SELECT *
FROM dim_employee
WHERE education_field LIKE '%Life Sciences%'
   OR education_field LIKE '%Medical%';

-- ============================================
-- Q17: Performance records for employees with a
--      doctoral degree (using a subquery).
-- ============================================
SELECT *
FROM fact_performance
WHERE employee_id IN (
    SELECT employee_id
    FROM dim_employee
    WHERE education_label = 'Doctor'
);

-- ============================================
-- Q18: Employee ID, department name, job role,
--      and monthly income for all staff.
-- ============================================
SELECT 
    fp.employee_id,
    d.department_name,
    jr.job_role,
    fp.monthly_income
FROM fact_performance fp
JOIN dim_department d ON fp.department_id = d.department_id
JOIN dim_job_role jr ON fp.role_id = jr.role_id
ORDER BY fp.employee_id;

-- ============================================
-- Q19: Total attrition count by job role and gender.
-- ============================================
SELECT 
    jr.job_role,
    e.gender,
    SUM(fp.attrition) AS attrition_count
FROM fact_performance fp
JOIN dim_job_role jr ON fp.role_id = jr.role_id
JOIN dim_employee e ON fp.employee_id = e.employee_id
WHERE fp.attrition = 1
GROUP BY jr.job_role, e.gender
ORDER BY attrition_count DESC;

-- ============================================
-- Q20: Employees with a tenure longer than the
--      company average (using a CTE).
-- ============================================
WITH avg_tenure AS (
    SELECT AVG(years_at_company) AS avg_years
    FROM fact_performance
)
SELECT 
    fp.employee_id,
    e.age,
    e.gender,
    fp.years_at_company,
    ROUND(at.avg_years, 2) AS company_avg_tenure
FROM fact_performance fp
JOIN dim_employee e ON fp.employee_id = e.employee_id
CROSS JOIN avg_tenure at
WHERE fp.years_at_company > at.avg_years
ORDER BY fp.years_at_company DESC;
