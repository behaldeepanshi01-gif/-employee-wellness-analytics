# Employee Wellness Analytics

End-to-end analytics project analyzing 1,500 employee wellness records merged from three data sources (HR System, Wellness Platform, Benefits/Claims). Covers wellness program impact, health outcomes, statistical modeling, engagement segmentation, and actionable recommendations.

## Project Structure

```
employee-wellness-analytics/
├── data/
│   └── employee_wellness.csv          # 1,500-row merged dataset
├── scripts/
│   ├── generate_data.py               # Simulates multi-source wellness data
│   └── wellness_queries.sql           # 7 SQL queries for analysis
├── notebooks/
│   └── wellness_analysis.py           # Full analysis with statistical tests
├── dashboards/
│   ├── 01_participation_by_dept.png
│   ├── 02_gym_impact.png
│   ├── 03_correlation_matrix.png
│   ├── 04_cost_by_department.png
│   └── 05_engagement_segments.png
└── README.md
```

## Data Sources Simulated

| Source | Fields | Description |
|--------|--------|-------------|
| HR System | employee_id, department, age, gender, tenure, work_type | Employee demographics |
| Wellness Platform | gym_membership, nutrition_program, health_screening, mental_health_sessions, wellness_events | Program participation |
| Benefits/Claims | stress_level, sick_days, satisfaction_score, bmi_category, annual_healthcare_cost | Health outcomes |

## Analysis Sections

1. **Wellness Program Participation** - Participation rates by department across gym, nutrition, and screening programs
2. **Wellness Impact on Health Outcomes** - Gym members vs non-members comparison with statistical testing
3. **Statistical Analysis** - T-tests for significance, correlation matrix across all wellness and health metrics
4. **Healthcare Cost Analysis** - Cost breakdown by department and BMI category
5. **Engagement Segmentation** - Composite engagement index with Low/Medium/High segments and outcome comparison

## Key Findings

- Gym members average **1.8 fewer sick days** (statistically significant, p < 0.05)
- Gym members report **0.9 lower stress** and **0.8 higher satisfaction**
- Highly engaged employees have lower healthcare costs ($4,960 vs $5,433 for low-engagement)
- Health screening completion is associated with lower annual healthcare costs
- Only 40% of employees have gym memberships; 25% participate in nutrition programs

## Recommendations

1. Expand gym membership subsidies - clear ROI through reduced sick days and healthcare costs
2. Target low-engagement departments with tailored wellness campaigns
3. Increase health screening participation through incentives
4. Invest in mental health resources - each session correlates with lower stress
5. Use engagement segmentation to personalize wellness outreach

## Tools Used

- **Python**: pandas, numpy, matplotlib, seaborn, scipy.stats
- **SQL**: Aggregation queries, engagement scoring, risk identification
- **Statistical Methods**: Independent t-tests, Pearson correlation, engagement segmentation

## How to Run

```bash
pip install pandas numpy matplotlib seaborn scipy
python scripts/generate_data.py
python notebooks/wellness_analysis.py
```

## Author

Deepanshi Behal | [LinkedIn](https://linkedin.com/in/bdeepanshi) | [GitHub](https://github.com/behaldeepanshi01-gif)
