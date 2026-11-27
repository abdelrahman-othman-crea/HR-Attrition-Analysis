-- Q1) Headcount, leavers and attrition rate by department
SELECT d.Department,
       COUNT(*)                                   AS headcount,
       SUM(e.AttritionFlag)                       AS leavers,
       ROUND(100.0 * SUM(e.AttritionFlag) / COUNT(*), 1) AS attrition_pct
FROM employees e
JOIN departments d ON d.DeptID = e.DeptID
GROUP BY d.Department
ORDER BY attrition_pct DESC;

-- Q2) Attrition rate and average income by job role (3-table join)
SELECT d.Department, r.JobRole,
       COUNT(*)                                   AS headcount,
       ROUND(100.0 * SUM(e.AttritionFlag) / COUNT(*), 1) AS attrition_pct,
       ROUND(AVG(c.MonthlyIncome), 0)             AS avg_income
FROM employees e
JOIN job_roles   r ON r.RoleID = e.RoleID
JOIN departments d ON d.DeptID = r.DeptID
JOIN compensation c ON c.EmpID = e.EmpID
GROUP BY d.Department, r.JobRole
ORDER BY attrition_pct DESC;

-- Q3) Average income of leavers vs stayers per job level
SELECT e.JobLevel, e.Attrition,
       COUNT(*)                       AS employees,
       ROUND(AVG(c.MonthlyIncome), 0) AS avg_income,
       ROUND(AVG(c.PercentSalaryHike), 1) AS avg_hike_pct
FROM employees e
JOIN compensation c ON c.EmpID = e.EmpID
GROUP BY e.JobLevel, e.Attrition
ORDER BY e.JobLevel, e.Attrition;

-- Q4) Overtime effect on attrition inside each department
SELECT d.Department, e.OverTime,
       COUNT(*) AS headcount,
       ROUND(100.0 * SUM(e.AttritionFlag) / COUNT(*), 1) AS attrition_pct
FROM employees e
JOIN departments d ON d.DeptID = e.DeptID
GROUP BY d.Department, e.OverTime
ORDER BY d.Department, e.OverTime;

-- Q5) Satisfaction scores: leavers vs stayers
SELECT e.Attrition,
       ROUND(AVG(s.JobSatisfaction), 2)          AS avg_job_sat,
       ROUND(AVG(s.EnvironmentSatisfaction), 2)  AS avg_env_sat,
       ROUND(AVG(s.RelationshipSatisfaction), 2) AS avg_rel_sat,
       ROUND(AVG(s.WorkLifeBalance), 2)          AS avg_wlb,
       ROUND(AVG(s.JobInvolvement), 2)           AS avg_involvement
FROM employees e
JOIN survey s ON s.EmpID = e.EmpID
GROUP BY e.Attrition;

-- Q6) Attrition by salary slab + stock option level (who is underpaid and unvested)
SELECT c.SalarySlab, c.StockOptionLevel,
       COUNT(*) AS headcount,
       ROUND(100.0 * SUM(e.AttritionFlag) / COUNT(*), 1) AS attrition_pct
FROM employees e
JOIN compensation c ON c.EmpID = e.EmpID
GROUP BY c.SalarySlab, c.StockOptionLevel
HAVING COUNT(*) >= 20
ORDER BY attrition_pct DESC;

-- Q7) Early-tenure risk: attrition by age group and tenure bucket
SELECT e.AgeGroup,
       CASE WHEN e.YearsAtCompany <= 2  THEN '0-2'
            WHEN e.YearsAtCompany <= 5  THEN '3-5'
            WHEN e.YearsAtCompany <= 10 THEN '6-10'
            ELSE '10+' END AS tenure_group,
       COUNT(*) AS headcount,
       ROUND(100.0 * SUM(e.AttritionFlag) / COUNT(*), 1) AS attrition_pct
FROM employees e
GROUP BY e.AgeGroup, tenure_group
HAVING COUNT(*) >= 20
ORDER BY attrition_pct DESC;

-- Q8) High-risk profile: overtime + low job satisfaction + income under 5k, by job role
SELECT r.JobRole,
       COUNT(*) AS at_risk_employees,
       SUM(e.AttritionFlag) AS already_left,
       ROUND(100.0 * SUM(e.AttritionFlag) / COUNT(*), 1) AS attrition_pct
FROM employees e
JOIN job_roles    r ON r.RoleID = e.RoleID
JOIN compensation c ON c.EmpID  = e.EmpID
JOIN survey       s ON s.EmpID  = e.EmpID
WHERE e.OverTime = 'Yes'
  AND s.JobSatisfaction <= 2
  AND c.MonthlyIncome < 5000
GROUP BY r.JobRole
ORDER BY at_risk_employees DESC;
