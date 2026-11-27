# HR Attrition Analysis

End-to-end analysis of an HR dataset (1,470 employees) to understand **why employees leave** and what the company can do about it.

**Tools:** Python (pandas, matplotlib, seaborn) · SQL (SQLite) · Power BI (DAX)

![Dashboard](charts/dashboard_page1_overview.png)

## Project Steps
1. **Data cleaning (Python):** removed duplicate employees, fixed inconsistent category values, filled missing values, dropped constant columns, added helper columns.
2. **Exploratory analysis (Python):** 8 charts on attrition by department, role, overtime, salary, age, tenure and satisfaction.
3. **SQL analysis:** the data is split into 5 related tables, then analysed with 8 `GROUP BY` / `JOIN` queries.
4. **Insights & recommendations:** findings turned into actions for HR.
5. **Power BI dashboard:** DAX measures and a 2-page interactive dashboard.

## Repository Structure
| Path | Content |
|---|---|
| `data/HR_Analytics.csv` | Raw dataset |
| `data/HR_Analytics_clean.csv` | Cleaned dataset (used by Power BI) |
| `clean_and_viz.py` | Cleaning, charts and building the SQLite database |
| `charts/` | Charts and dashboard screenshot |
| `sql/queries.sql` | 8 SQL queries |
| `sql/hr.db` | SQLite database (departments, job_roles, employees, compensation, survey) |
| `insights_recommendations.md` | Key insights and recommendations |
| `powerbi_dax_and_dashboard.md` | DAX measures and dashboard layout |
| `powerbi/HR_Dashboard.pbip` | Power BI dashboard |

## Key Insights
- Overall attrition is **16.1%** (237 of 1,470 employees).
- Employees working **overtime** leave at **30.5%** vs **10.4%** without overtime.
- **Sales Representatives** have the highest attrition (**39.8%**).
- Employees in their **first 2 years** leave at **29.8%**; aged 18-25 in their first 2 years: **47.9%**.
- Low salary (under 5k) with **no stock options**: **30.9%** attrition.
- **41 active employees** match the high-risk profile (overtime + low job satisfaction + income under 5k).

Full details: [insights_recommendations.md](insights_recommendations.md)

## How to Run
```bash
pip install -r requirements.txt
python clean_and_viz.py
```
This regenerates the cleaned CSV, the charts and `sql/hr.db`. Run `sql/queries.sql` against `sql/hr.db` with any SQLite client.

Open `powerbi/HR_Dashboard.pbip` in Power BI Desktop and click **Refresh**. If the project folder is in a different location, update the file path in **Transform data → Data source settings**.
