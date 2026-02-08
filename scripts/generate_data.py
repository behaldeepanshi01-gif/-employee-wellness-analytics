"""
Generate simulated Employee Wellness dataset (1,500+ rows)
for Employee Wellness Analytics project.
Simulates data from multiple wellness sources merged into one analyzable dataset.
"""

import numpy as np
import pandas as pd

np.random.seed(42)
n = 1500

# ---- SOURCE 1: Employee Demographics (HR System) ----
employee_ids = range(1001, 1001 + n)
departments = np.random.choice(["Operations", "Customer Service", "Finance", "IT", "Marketing", "HR", "Engineering"], n, p=[0.25, 0.20, 0.12, 0.15, 0.10, 0.08, 0.10])
age = np.random.randint(22, 62, n)
tenure_years = np.random.randint(0, 25, n)
gender = np.random.choice(["Male", "Female", "Non-Binary"], n, p=[0.48, 0.48, 0.04])
work_type = np.random.choice(["On-Site", "Remote", "Hybrid"], n, p=[0.50, 0.20, 0.30])

# ---- SOURCE 2: Wellness Program Participation (Wellness Platform) ----
gym_membership = np.random.choice(["Yes", "No"], n, p=[0.40, 0.60])
mental_health_sessions = np.random.poisson(2, n)
nutrition_program = np.random.choice(["Yes", "No"], n, p=[0.25, 0.75])
health_screening = np.random.choice(["Completed", "Not Completed"], n, p=[0.55, 0.45])
wellness_events_attended = np.random.randint(0, 8, n)

# ---- SOURCE 3: Health Outcomes (Benefits/Claims Data) ----
# Stress level influenced by department and wellness participation
base_stress = np.random.normal(5.5, 2, n)
stress_reduction = np.where(gym_membership == "Yes", -0.8, 0) + np.where(nutrition_program == "Yes", -0.5, 0) - mental_health_sessions * 0.15
stress_level = np.clip(base_stress + stress_reduction, 1, 10).round(1)

# Sick days influenced by wellness participation
base_sick = np.random.poisson(6, n)
sick_reduction = np.where(gym_membership == "Yes", -2, 0) + np.where(health_screening == "Completed", -1, 0) + np.where(nutrition_program == "Yes", -1, 0)
sick_days = np.clip(base_sick + sick_reduction, 0, 20).astype(int)

# Satisfaction score influenced by wellness
base_satisfaction = np.random.normal(6.5, 1.5, n)
satisfaction_boost = np.where(gym_membership == "Yes", 0.7, 0) + np.where(nutrition_program == "Yes", 0.5, 0) + mental_health_sessions * 0.1 + wellness_events_attended * 0.1
satisfaction_score = np.clip(base_satisfaction + satisfaction_boost, 1, 10).round(1)

# BMI category
bmi_probs_gym = [0.35, 0.40, 0.20, 0.05]
bmi_probs_no = [0.20, 0.35, 0.30, 0.15]
bmi_category = []
for g in gym_membership:
    if g == "Yes":
        bmi_category.append(np.random.choice(["Normal", "Overweight", "Obese", "Underweight"], p=bmi_probs_gym))
    else:
        bmi_category.append(np.random.choice(["Normal", "Overweight", "Obese", "Underweight"], p=bmi_probs_no))

# Annual healthcare cost
base_cost = np.random.normal(4500, 1500, n)
cost_adjustment = np.where(np.array(bmi_category) == "Obese", 2000, 0) + np.where(np.array(bmi_category) == "Overweight", 800, 0) - np.where(health_screening == "Completed", 500, 0)
healthcare_cost = np.clip(base_cost + cost_adjustment, 500, 15000).round(2)

# ---- BUILD DATAFRAME ----
df = pd.DataFrame({
    "employee_id": employee_ids,
    "department": departments,
    "age": age,
    "gender": gender,
    "tenure_years": tenure_years,
    "work_type": work_type,
    "gym_membership": gym_membership,
    "mental_health_sessions": mental_health_sessions,
    "nutrition_program": nutrition_program,
    "health_screening": health_screening,
    "wellness_events_attended": wellness_events_attended,
    "stress_level": stress_level,
    "sick_days": sick_days,
    "satisfaction_score": satisfaction_score,
    "bmi_category": bmi_category,
    "annual_healthcare_cost": healthcare_cost,
})

# Save
df.to_csv("C:/Users/Deepanshi/Desktop/employee-wellness-analytics/data/employee_wellness.csv", index=False)
print(f"Dataset created: {len(df)} employees")
print(f"\nDepartments:\n{df['department'].value_counts()}")
print(f"\nGym Membership:\n{df['gym_membership'].value_counts()}")
print(f"\nAvg Stress: {df['stress_level'].mean():.1f}")
print(f"Avg Sick Days: {df['sick_days'].mean():.1f}")
print(f"Avg Satisfaction: {df['satisfaction_score'].mean():.1f}")
print(f"Avg Healthcare Cost: ${df['annual_healthcare_cost'].mean():,.2f}")
