-- ============================================================
-- Employee Wellness Analytics - SQL Queries
-- Dataset: 1,500 employee wellness records
-- Sources: HR System, Wellness Platform, Benefits/Claims
-- ============================================================

-- 1. Wellness Program Participation Rates by Department
SELECT
    department,
    COUNT(*) AS total_employees,
    ROUND(100.0 * SUM(CASE WHEN gym_membership = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS gym_pct,
    ROUND(100.0 * SUM(CASE WHEN nutrition_program = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS nutrition_pct,
    ROUND(100.0 * SUM(CASE WHEN health_screening = 'Completed' THEN 1 ELSE 0 END) / COUNT(*), 1) AS screening_pct,
    ROUND(AVG(mental_health_sessions), 1) AS avg_mh_sessions,
    ROUND(AVG(wellness_events_attended), 1) AS avg_events
FROM employee_wellness
GROUP BY department
ORDER BY gym_pct DESC;


-- 2. Health Outcomes: Gym Members vs Non-Members
SELECT
    gym_membership,
    COUNT(*) AS n,
    ROUND(AVG(stress_level), 2) AS avg_stress,
    ROUND(AVG(sick_days), 2) AS avg_sick_days,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction,
    ROUND(AVG(annual_healthcare_cost), 2) AS avg_cost
FROM employee_wellness
GROUP BY gym_membership;


-- 3. Healthcare Cost by BMI Category and Wellness Participation
SELECT
    bmi_category,
    gym_membership,
    COUNT(*) AS n,
    ROUND(AVG(annual_healthcare_cost), 2) AS avg_cost,
    ROUND(AVG(sick_days), 2) AS avg_sick_days
FROM employee_wellness
GROUP BY bmi_category, gym_membership
ORDER BY bmi_category, gym_membership;


-- 4. Department-Level Healthcare Cost Summary
SELECT
    department,
    COUNT(*) AS employees,
    ROUND(AVG(annual_healthcare_cost), 2) AS avg_cost,
    ROUND(MIN(annual_healthcare_cost), 2) AS min_cost,
    ROUND(MAX(annual_healthcare_cost), 2) AS max_cost,
    ROUND(SUM(annual_healthcare_cost), 2) AS total_cost
FROM employee_wellness
GROUP BY department
ORDER BY avg_cost DESC;


-- 5. Engagement Segmentation: Low / Medium / High
SELECT
    CASE
        WHEN engagement_score <= 1.0 THEN 'Low Engagement'
        WHEN engagement_score <= 2.0 THEN 'Medium Engagement'
        ELSE 'High Engagement'
    END AS segment,
    COUNT(*) AS n,
    ROUND(AVG(stress_level), 2) AS avg_stress,
    ROUND(AVG(sick_days), 2) AS avg_sick_days,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction,
    ROUND(AVG(annual_healthcare_cost), 2) AS avg_cost
FROM (
    SELECT *,
        (CASE WHEN gym_membership = 'Yes' THEN 1 ELSE 0 END)
        + (CASE WHEN nutrition_program = 'Yes' THEN 1 ELSE 0 END)
        + (CASE WHEN health_screening = 'Completed' THEN 1 ELSE 0 END)
        + LEAST(mental_health_sessions, 3) / 3.0
        + LEAST(wellness_events_attended, 5) / 5.0
    AS engagement_score
    FROM employee_wellness
) scored
GROUP BY segment
ORDER BY avg_cost DESC;


-- 6. Mental Health Sessions Impact on Stress and Satisfaction
SELECT
    mental_health_sessions,
    COUNT(*) AS n,
    ROUND(AVG(stress_level), 2) AS avg_stress,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction,
    ROUND(AVG(sick_days), 2) AS avg_sick_days
FROM employee_wellness
GROUP BY mental_health_sessions
ORDER BY mental_health_sessions;


-- 7. High-Risk Employees: High Stress + High Cost + Low Satisfaction
SELECT
    employee_id,
    department,
    stress_level,
    sick_days,
    satisfaction_score,
    annual_healthcare_cost,
    gym_membership,
    nutrition_program,
    health_screening
FROM employee_wellness
WHERE stress_level >= 7
  AND annual_healthcare_cost > 6000
  AND satisfaction_score < 5
ORDER BY annual_healthcare_cost DESC
LIMIT 20;
