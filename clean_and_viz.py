import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).parent
CHARTS = BASE / "charts"
CHARTS.mkdir(exist_ok=True)

df = pd.read_csv(BASE / "data" / "HR_Analytics.csv", encoding="utf-8-sig")
raw_rows = len(df)
print("Raw shape:", df.shape)

df = (df.assign(_nulls=df.isna().sum(axis=1))
        .sort_values(["EmpID", "_nulls"])
        .drop_duplicates("EmpID", keep="first")
        .drop(columns="_nulls"))

df["BusinessTravel"] = df["BusinessTravel"].replace({"TravelRarely": "Travel_Rarely"})

med = df.groupby("YearsInCurrentRole")["YearsWithCurrManager"].transform("median")
df["YearsWithCurrManager"] = (df["YearsWithCurrManager"].fillna(med)
                              .fillna(df["YearsWithCurrManager"].median())
                              .clip(upper=df["YearsAtCompany"]).round().astype(int))

df = df.drop(columns=["EmployeeCount", "Over18", "StandardHours"])

df["AttritionFlag"] = (df["Attrition"] == "Yes").astype(int)
edu = {1: "Below College", 2: "College", 3: "Bachelor", 4: "Master", 5: "Doctor"}
lvl = {1: "Low", 2: "Medium", 3: "High", 4: "Very High"}
df["EducationLevel"] = df["Education"].map(edu)
df["JobSatisfactionLevel"] = df["JobSatisfaction"].map(lvl)
df["WorkLifeBalanceLevel"] = df["WorkLifeBalance"].map({1: "Bad", 2: "Good", 3: "Better", 4: "Best"})
df["TenureGroup"] = pd.cut(df["YearsAtCompany"], [-1, 2, 5, 10, 40],
                           labels=["0-2", "3-5", "6-10", "10+"]).astype(str)

assert df["EmpID"].is_unique
assert df.isna().sum().sum() == 0
assert set(df["BusinessTravel"]) == {"Travel_Rarely", "Travel_Frequently", "Non-Travel"}
assert (df["YearsWithCurrManager"] <= df["YearsAtCompany"]).all()
assert (df["YearsInCurrentRole"] <= df["YearsAtCompany"]).all()
print(f"Clean shape: {df.shape}  (removed {raw_rows - len(df)} duplicate rows)")

df.to_csv(BASE / "data" / "HR_Analytics_clean.csv", index=False)

dept = df[["Department"]].drop_duplicates().reset_index(drop=True)
dept["DeptID"] = dept.index + 1
role = df[["JobRole", "Department"]].drop_duplicates().merge(dept, on="Department")
role = role[["JobRole", "DeptID"]].reset_index(drop=True)
role["RoleID"] = role.index + 1

emp = (df.merge(dept, on="Department").merge(role, on=["JobRole", "DeptID"]))
employees = emp[["EmpID", "Age", "AgeGroup", "Gender", "MaritalStatus", "Education", "EducationField",
                 "DistanceFromHome", "BusinessTravel", "OverTime", "DeptID", "RoleID", "JobLevel",
                 "TotalWorkingYears", "NumCompaniesWorked", "YearsAtCompany", "YearsInCurrentRole",
                 "YearsSinceLastPromotion", "YearsWithCurrManager", "TrainingTimesLastYear",
                 "Attrition", "AttritionFlag"]]
compensation = emp[["EmpID", "MonthlyIncome", "SalarySlab", "DailyRate", "HourlyRate", "MonthlyRate",
                    "PercentSalaryHike", "StockOptionLevel"]]
survey = emp[["EmpID", "EnvironmentSatisfaction", "JobSatisfaction", "RelationshipSatisfaction",
              "WorkLifeBalance", "JobInvolvement", "PerformanceRating"]]

with sqlite3.connect(BASE / "sql" / "hr.db") as con:
    dept[["DeptID", "Department"]].to_sql("departments", con, if_exists="replace", index=False)
    role[["RoleID", "JobRole", "DeptID"]].to_sql("job_roles", con, if_exists="replace", index=False)
    employees.to_sql("employees", con, if_exists="replace", index=False)
    compensation.to_sql("compensation", con, if_exists="replace", index=False)
    survey.to_sql("survey", con, if_exists="replace", index=False)

sns.set_theme(style="whitegrid", palette="Set2")


def attr_rate(col, ax, title, order=None):
    r = (df.groupby(col)["AttritionFlag"].mean() * 100)
    r = r.reindex(order) if order else r.sort_values(ascending=False)
    sns.barplot(x=r.index.astype(str), y=r.values, ax=ax, color="#e07a5f")
    ax.axhline(df["AttritionFlag"].mean() * 100, ls="--", c="gray", lw=1, label="Company avg")
    ax.set(title=title, xlabel="", ylabel="Attrition %")
    ax.tick_params(axis="x", rotation=30)
    for i, v in enumerate(r.values):
        ax.text(i, v + 0.5, f"{v:.1f}%", ha="center", fontsize=8)
    ax.legend(fontsize=8)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(CHARTS / name, dpi=120)
    plt.close(fig)


fig, ax = plt.subplots(figsize=(5, 5))
c = df["Attrition"].value_counts()
ax.pie(c, labels=c.index, autopct="%1.1f%%", colors=["#81b29a", "#e07a5f"], startangle=90,
       wedgeprops=dict(width=0.4))
ax.set_title(f"Overall Attrition (n={len(df)})")
save(fig, "01_attrition_overall.png")

fig, axes = plt.subplots(1, 2, figsize=(14, 5), gridspec_kw={"width_ratios": [1, 2.5]})
attr_rate("Department", axes[0], "Attrition % by Department")
attr_rate("JobRole", axes[1], "Attrition % by Job Role")
save(fig, "02_attrition_dept_role.png")

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
attr_rate("OverTime", axes[0], "Attrition % by OverTime")
attr_rate("BusinessTravel", axes[1], "Attrition % by Business Travel")
attr_rate("MaritalStatus", axes[2], "Attrition % by Marital Status")
save(fig, "03_attrition_overtime_travel_marital.png")

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
attr_rate("AgeGroup", axes[0], "Attrition % by Age Group", ["18-25", "26-35", "36-45", "46-55", "55+"])
attr_rate("SalarySlab", axes[1], "Attrition % by Salary Slab", ["Upto 5k", "5k-10k", "10k-15k", "15k+"])
attr_rate("TenureGroup", axes[2], "Attrition % by Years at Company", ["0-2", "3-5", "6-10", "10+"])
save(fig, "04_attrition_age_salary_tenure.png")

fig, ax = plt.subplots(figsize=(8, 5))
sns.boxplot(data=df, x="Attrition", y="MonthlyIncome", hue="Attrition",
            palette={"No": "#81b29a", "Yes": "#e07a5f"}, ax=ax, legend=False)
ax.set_title("Monthly Income vs Attrition")
save(fig, "05_income_vs_attrition.png")

fig, axes = plt.subplots(1, 4, figsize=(18, 4.5))
for ax, col in zip(axes, ["JobSatisfaction", "EnvironmentSatisfaction", "WorkLifeBalance", "JobInvolvement"]):
    attr_rate(col, ax, f"Attrition % by {col}", [1, 2, 3, 4])
save(fig, "06_attrition_satisfaction.png")

num = df[["Age", "MonthlyIncome", "JobLevel", "TotalWorkingYears", "YearsAtCompany", "YearsInCurrentRole",
          "YearsWithCurrManager", "YearsSinceLastPromotion", "DistanceFromHome", "JobSatisfaction",
          "EnvironmentSatisfaction", "WorkLifeBalance", "StockOptionLevel", "AttritionFlag"]]
fig, ax = plt.subplots(figsize=(11, 9))
sns.heatmap(num.corr(), annot=True, fmt=".2f", cmap="RdBu_r", center=0, ax=ax, annot_kws={"size": 7})
ax.set_title("Correlation Matrix")
save(fig, "07_correlation_heatmap.png")

fig, ax = plt.subplots(figsize=(8, 5))
sns.countplot(data=df, x="Department", hue="Gender", ax=ax)
ax.set_title("Headcount by Department & Gender")
save(fig, "08_headcount_dept_gender.png")

print("Charts saved to", CHARTS)
