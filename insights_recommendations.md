# HR Analytics – Insights & Recommendations

**Dataset:** 1,470 employees after cleaning (1,480 raw rows, 10 duplicates removed).
**Overall attrition:** 237 leavers = **16.1%**.

## Data cleaning summary
| Issue | Fix |
|---|---|
| 7 exact duplicate rows + 3 EmpIDs duplicated with a missing value | Kept the most complete row per `EmpID` (1,480 → 1,470) |
| `BusinessTravel` had `TravelRarely` (8 rows) next to `Travel_Rarely` | Unified to `Travel_Rarely` |
| 57 nulls in `YearsWithCurrManager` | Median of employees with the same `YearsInCurrentRole`, capped at `YearsAtCompany` |
| `EmployeeCount`, `Over18`, `StandardHours` are constant | Dropped |
| Codes 1–5 hard to read | Added `EducationLevel`, `JobSatisfactionLevel`, `WorkLifeBalanceLevel`, `TenureGroup`, `AttritionFlag` |

## Key insights
1. **Overtime is the #1 driver.** Attrition is **30.5%** with overtime vs **10.4%** without (3x). Only 28% of staff work overtime, but they are **54% of all leavers**. In Sales, overtime staff leave at **37.5%** (Q4).
2. **Sales has the highest attrition (20.6%)**, then HR (19.0%); R&D is lowest (13.8%) (Q1).
3. **Sales Representatives lose 4 in 10 (39.8%)**, followed by Laboratory Technicians (23.9%) and HR staff (23.1%). These are also the lowest-paid roles (avg ≈ $2.6k–4.2k/month). Managers and Directors are under 6% (Q2).
4. **Pay matters most at the bottom.** "Up to 5k" slab: **21.8%** attrition vs **3.8%** for 15k+. Leavers' median income is **$3.2k** vs **$5.2k** for stayers. At job levels 3–4, leavers also received lower salary hikes (≈13–14% vs 15.4%) (Q3).
5. **No stock options + low pay = the riskiest pay group: 30.9% attrition** (346 employees). Any stock option level 1–2 cuts attrition to under 10% (Q6).
6. **The first 2 years are critical.** Tenure 0–2 years: **29.8%** attrition. Young + new employees (18–25, 0–2 yrs) leave at **47.9%**, 26–35 + new at **36.6%** (Q7).
7. **Single employees (25.5%)** and **frequent travelers (24.9%)** leave at about 2x the rate of married/divorced (10–12%) and non-travelers (8%). Living over 10 km away raises attrition to 20.9% vs 14.0%.
8. **Low engagement shows up before people leave.** Score 1 vs 4: Job Involvement 33.7% vs 9.0%, Work-Life Balance 31.2% vs 17.6%, Environment Satisfaction 25.4% vs 13.5%, Job Satisfaction 22.8% vs 11.3%. Leavers score lower on every survey item (Q5).
9. **High-risk profile** (overtime + job satisfaction ≤ 2 + income < 5k): 79 employees, **38 already left (48%)**, 87.5% among Sales Reps. Research Scientists (36) and Lab Technicians (20) are the largest groups of this profile still employed (Q8).

## Recommendations
1. **Cap and rebalance overtime**, starting in Sales and R&D lab roles: overtime limits, extra hiring where overtime is chronic, and paid comp-time.
2. **Review pay for entry-level roles** (Sales Rep, Lab Technician, Research Scientist, HR) against the market, and set a clearer link between performance and salary hike for levels 3–4.
3. **Extend stock options (level 1+) to low-paid staff with 0 options.** This group has the highest attrition (30.9%) while level 1–2 holders stay at under 10%.
4. **Strengthen onboarding for the first 2 years**: a buddy/mentor program, 30-60-90 day check-ins, and a clear career path for under-30 hires.
5. **Reduce travel load** for frequent travelers (rotation, remote meetings) and offer **hybrid/remote options or transport support** for staff living far away.
6. **Run quarterly pulse surveys** and act on scores of 1 (involvement, work-life balance, environment). Train managers to follow up on low scores.
7. **Build an early-warning list** with the Q8 profile (overtime + low satisfaction + low pay) and hold stay-interviews with those employees now; track it as a KPI in the Power BI dashboard.

> Note: these findings are correlations from one snapshot of data, not proven causes. Test recommendations with a pilot group before company-wide rollout.
