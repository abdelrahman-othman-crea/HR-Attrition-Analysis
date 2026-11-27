# Power BI – DAX + Dashboard Build Guide

## 1) Load the data
1. Power BI Desktop → **Get Data → Text/CSV** → `HR_Analytics_clean.csv` → **Load**.
2. Rename the table to **`HR`** (all DAX below uses that name).
3. Create an empty table for measures: **Home → Enter Data** → name it `_Measures` → Load. Put every measure in it.

## 2) Calculated columns (Table view → HR → New column)

```dax
Income Band =
SWITCH ( TRUE (),
    HR[MonthlyIncome] < 3000,  "1. < 3k",
    HR[MonthlyIncome] < 6000,  "2. 3k-6k",
    HR[MonthlyIncome] < 10000, "3. 6k-10k",
    "4. 10k+" )
```

```dax
Distance Band =
IF ( HR[DistanceFromHome] > 10, "Far (>10 km)", "Near (<=10 km)" )
```

```dax
High Risk Flag =
IF (
    HR[OverTime] = "Yes" && HR[JobSatisfaction] <= 2 && HR[MonthlyIncome] < 5000,
    "High Risk", "Normal" )
```

```dax
Tenure Sort =
SWITCH ( HR[TenureGroup], "0-2", 1, "3-5", 2, "6-10", 3, "10+", 4 )
```
Select `TenureGroup` → **Column tools → Sort by column → Tenure Sort**. Do the same idea for `SalarySlab` if needed.

## 3) Measures (`_Measures` → New measure)

```dax
Total Employees = COUNTROWS ( HR )

Leavers = CALCULATE ( COUNTROWS ( HR ), HR[Attrition] = "Yes" )

Active Employees = [Total Employees] - [Leavers]

Attrition Rate = DIVIDE ( [Leavers], [Total Employees] )

Avg Monthly Income = AVERAGE ( HR[MonthlyIncome] )

Avg Age = AVERAGE ( HR[Age] )

Avg Years at Company = AVERAGE ( HR[YearsAtCompany] )

Avg Job Satisfaction = AVERAGE ( HR[JobSatisfaction] )

Avg Work Life Balance = AVERAGE ( HR[WorkLifeBalance] )
```

```dax
-- Attrition among overtime staff vs others
Attrition Rate OT =
CALCULATE ( [Attrition Rate], HR[OverTime] = "Yes" )

Attrition Rate No OT =
CALCULATE ( [Attrition Rate], HR[OverTime] = "No" )

OT Attrition Multiplier = DIVIDE ( [Attrition Rate OT], [Attrition Rate No OT] )
```

```dax
-- Compare any slice with the whole company (ignores visual filters)
Company Attrition Rate =
CALCULATE ( [Attrition Rate], REMOVEFILTERS ( HR ) )

Attrition vs Company =
[Attrition Rate] - [Company Attrition Rate]
```

```dax
-- Income gap between stayers and leavers
Avg Income Stayers = CALCULATE ( [Avg Monthly Income], HR[Attrition] = "No" )
Avg Income Leavers = CALCULATE ( [Avg Monthly Income], HR[Attrition] = "Yes" )
Income Gap % = DIVIDE ( [Avg Income Stayers] - [Avg Income Leavers], [Avg Income Stayers] )
```

```dax
-- Share of all leavers coming from the current slice
% of Total Leavers =
DIVIDE ( [Leavers], CALCULATE ( [Leavers], REMOVEFILTERS ( HR ) ) )
```

```dax
-- Early-warning list size (still employed + high-risk profile)
At Risk Active Employees =
CALCULATE (
    COUNTROWS ( HR ),
    HR[High Risk Flag] = "High Risk",
    HR[Attrition] = "No" )
```

```dax
-- Rank job roles by attrition (for Top-N visuals)
Role Attrition Rank =
RANKX ( ALL ( HR[JobRole] ), [Attrition Rate], , DESC, DENSE )
```

```dax
-- Conditional colour for bars: red when above company average
Attrition Color =
IF ( [Attrition Rate] > [Company Attrition Rate], "#E07A5F", "#81B29A" )
```

**Format:** `Attrition Rate`, `Attrition Rate OT/No OT`, `Company Attrition Rate`, `Attrition vs Company`, `Income Gap %`, `% of Total Leavers` → Percentage, 1 decimal. Income measures → Currency, 0 decimals.

Expected values to check your work: Total Employees **1,470**, Leavers **237**, Attrition Rate **16.1%**, Attrition Rate OT **30.5%**, No OT **10.4%**, At Risk Active Employees **41**.

## 4) Dashboard layout (2 pages)

### Page 1 – Overview
| Area | Visual | Fields |
|---|---|---|
| Top row | 5 **Cards** | Total Employees, Leavers, Attrition Rate, Avg Monthly Income, Avg Years at Company |
| Left | **Donut** | Legend: Attrition, Values: Total Employees |
| Middle | **Clustered bar** | Y: Department, X: Attrition Rate (bar colour → fx → Field value → `Attrition Color`) |
| Right | **Clustered bar** | Y: JobRole, X: Attrition Rate, sorted descending |
| Bottom-left | **Column chart** | X: AgeGroup, Y: Attrition Rate |
| Bottom-right | **Column chart** | X: TenureGroup, Y: Attrition Rate |
| Side panel | **Slicers** | Department, Gender, AgeGroup, OverTime |

### Page 2 – Attrition Drivers
| Area | Visual | Fields |
|---|---|---|
| Top row | Cards | Attrition Rate OT, Attrition Rate No OT, OT Attrition Multiplier, Income Gap %, At Risk Active Employees |
| Left | **Clustered column** | X: Department, Legend: OverTime, Y: Attrition Rate |
| Middle | **Column chart** | X: SalarySlab, Y: Attrition Rate |
| Right | **Matrix (heatmap)** | Rows: SalarySlab, Columns: StockOptionLevel, Values: Attrition Rate (Conditional formatting → Background colour) |
| Bottom-left | **Line/column** | X: JobSatisfactionLevel, Y: Attrition Rate |
| Bottom-middle | **Bar** | Y: BusinessTravel / MaritalStatus, X: Attrition Rate |
| Bottom-right | **Table** (early-warning list) | EmpID, JobRole, Department, MonthlyIncome, JobSatisfaction, OverTime – filter: High Risk Flag = "High Risk", Attrition = "No" |

### Design tips
- Theme: **View → Themes** → pick one, then use red (#E07A5F) for attrition and green (#81B29A) for stayers on every page.
- Add a title text box on each page and a small "Key insight" text box under the main chart.
- **Edit interactions** so slicers filter all visuals; turn on **drill-through** from JobRole to a details table if you want a 3rd page.
- Save as `HR_Attrition_Dashboard.pbix`.
