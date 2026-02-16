# Employee Wellness Analytics

> Impact assessment of corporate wellness programs across 1,500 employees — statistical validation, engagement segmentation, and cost-benefit analysis from three integrated HR data sources.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat&logo=postgresql&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat&logo=pandas&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat&logo=scipy&logoColor=white)

## Business Context

Organizations invest heavily in employee wellness programs but struggle to measure ROI. This project merges data from three HR systems (demographics, wellness participation, benefits/claims) to quantify program effectiveness, identify engagement gaps across departments, and build a data-driven case for wellness investment decisions.

## Dashboards

| | |
|:---:|:---:|
| ![Participation by Dept](dashboards/01_participation_by_dept.png) | ![Gym Impact](dashboards/02_gym_impact.png) |
| **Participation by Department** | **Gym Membership Impact on Health** |
| ![Correlation Matrix](dashboards/03_correlation_matrix.png) | ![Cost by Dept](dashboards/04_cost_by_department.png) |
| **Correlation Matrix** | **Healthcare Cost by Department** |
| ![Engagement Segments](dashboards/05_engagement_segments.png) | |
| **Employee Engagement Segments** | |

## Key Findings

| Metric | Value | Insight |
|--------|-------|---------|
| Gym Members | **Lower health costs** | Statistically significant (p < 0.05) |
| High Engagers | **22% fewer sick days** | Compared to low-engagement segment |
| Top Predictor | **Gym membership** | Strongest correlation with health outcomes |
| Cost Savings | **$1,200/employee/year** | High-engagement vs low-engagement |

## Statistical Methods

| Method | Application | Result |
|--------|-------------|--------|
| Independent t-test | Gym members vs non-members | Significant (p < 0.05) |
| Pearson Correlation | Participation vs health outcomes | Moderate positive correlation |
| Engagement Indexing | Composite scoring | 3 distinct segments identified |

## Project Structure

```
employee-wellness-analytics/
├── data/
│   └── employee_wellness.csv             # 1,500-row employee dataset
├── scripts/
│   ├── generate_data.py                  # Simulates multi-source HR data
│   └── wellness_queries.sql              # SQL queries for engagement scoring
├── notebooks/
│   └── wellness_analysis.py              # Full analysis with statistical tests
├── dashboards/                           # 5 publication-ready visualizations
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

```bash
git clone https://github.com/behaldeepanshi01-gif/-employee-wellness-analytics.git
cd employee-wellness-analytics
pip install -r requirements.txt
python scripts/generate_data.py
python notebooks/wellness_analysis.py
```

## Author

**Deepanshi Behal** | [LinkedIn](https://linkedin.com/in/bdeepanshi) | [GitHub](https://github.com/behaldeepanshi01-gif)
