"""Seed placeholder data into the SQLite database."""
from .database import SessionLocal
from .models import Project, Skill, Experience


PROJECTS = [
    {
        "title": "DataLens",
        "description": "Interactive data-exploration dashboard with auto-generated charts from CSV uploads.",
        "long_description": (
            "Developed a drag-and-drop CSV data exploration dashboard. The backend utilizes Python, Pandas, "
            "and NumPy for automated exploratory data analysis (EDA), generating statistical summaries, "
            "correlation matrices, and identifying outliers. The frontend is built using React, Vite, and Plotly, "
            "enabling interactive charting and visual slicing of multi-dimensional data."
        ),
        "tech_stack": ["Python", "Pandas", "NumPy", "FastAPI", "React", "Plotly", "Vite"],
        "github_url": "https://github.com/yourusername/datalens",
        "demo_url": None,
        "featured": 1,
    },
    {
        "title": "Retail Sales & Churn Analytics",
        "description": "End-to-end data analysis pipeline segmenting customers and predicting churn patterns.",
        "long_description": (
            "Analyzed a transactional database of 100k+ records. Wrote complex SQL queries for RFM "
            "(Recency, Frequency, Monetary) analysis and cohort analysis. Built predictive churn models "
            "using scikit-learn, and designed an interactive dashboard showcasing key business metrics, "
            "customer lifetime value, and regional performance."
        ),
        "tech_stack": ["Python", "Pandas", "SQL", "Scikit-Learn", "Matplotlib", "Seaborn"],
        "github_url": "https://github.com/yourusername/sales-analytics",
        "demo_url": None,
        "featured": 1,
    },
    {
        "title": "Financial ETL & Analytics Pipeline",
        "description": "An automated data extraction, transformation, and loading (ETL) pipeline for financial assets.",
        "long_description": (
            "Designed an ETL pipeline that retrieves stock market data daily from public API endpoints, "
            "transforms raw metrics using Python (Pandas), and stores them in a structured SQLite database. "
            "Utilized C for custom high-performance data compression algorithms to optimize raw time-series storage."
        ),
        "tech_stack": ["Python", "Pandas", "C", "SQLite", "APIs", "Matplotlib"],
        "github_url": "https://github.com/yourusername/financial-etl",
        "demo_url": None,
        "featured": 1,
    },
    {
        "title": "EduAnalytics Engine",
        "description": "Statistical analysis model investigating student performance correlation with study environments.",
        "long_description": (
            "Built a statistical model to analyze demographic and performance metrics from university student logs. "
            "Implemented correlation analysis, ANOVA testing, and multivariate linear regression using Statsmodels "
            "and Java for data ingestion/parsing. Visualized findings on learning curve distributions."
        ),
        "tech_stack": ["Java", "Python", "Pandas", "Statsmodels", "Seaborn", "Jupyter"],
        "github_url": "https://github.com/yourusername/eduanalytics",
        "demo_url": None,
        "featured": 0,
    },
]

SKILLS = [
    # Languages
    {"name": "Python", "category": "Languages", "level": 95},
    {"name": "SQL", "category": "Languages", "level": 90},
    {"name": "Java", "category": "Languages", "level": 85},
    {"name": "C", "category": "Languages", "level": 80},
    # Analytics & Viz
    {"name": "Pandas / NumPy", "category": "Analytics", "level": 92},
    {"name": "Tableau / PowerBI", "category": "Analytics", "level": 85},
    {"name": "Matplotlib / Seaborn", "category": "Analytics", "level": 88},
    {"name": "Exploratory Data Analysis", "category": "Analytics", "level": 90},
    {"name": "Statistical Modeling", "category": "Analytics", "level": 80},
    # Databases
    {"name": "PostgreSQL", "category": "Databases", "level": 85},
    {"name": "SQLite / MySQL", "category": "Databases", "level": 88},
    {"name": "ETL Pipelines", "category": "Databases", "level": 82},
    # Tools
    {"name": "Git / GitHub", "category": "Tools", "level": 90},
    {"name": "Jupyter Notebook", "category": "Tools", "level": 92},
    {"name": "Excel (Advanced)", "category": "Tools", "level": 88},
    {"name": "VS Code", "category": "Tools", "level": 95},
]

EXPERIENCE = [
    {
        "title": "Student Data Analyst",
        "organization": "University Research Group",
        "type": "research",
        "start_date": "Sep 2024",
        "end_date": "Present",
        "description": (
            "Cleaned and analyzed campus academic performance datasets containing 10k+ rows. "
            "Designed custom dashboards using Pandas, Seaborn, and Tableau, helping faculty identify "
            "students requiring additional tutoring. Implemented Java-based parsers to ingest legacy academic records."
        ),
        "location": "Remote",
    },
    {
        "title": "Data Analyst Intern",
        "organization": "Apex Retail Solutions",
        "type": "internship",
        "start_date": "May 2025",
        "end_date": "Aug 2025",
        "description": (
            "Analyzed retail sales databases using SQL and Python. Built automated ETL pipelines that saved "
            "5+ hours of manual reporting per week. Generated predictive customer retention models and segmented "
            "customer cohorts, presenting visual reports to business leaders."
        ),
        "location": "Mumbai, India",
    },
    {
        "title": "Winner — Best Data Insight Hack",
        "organization": "FinData Hackathon 2025",
        "type": "hackathon",
        "start_date": "Oct 2025",
        "end_date": None,
        "description": (
            "Collaborated with a team to analyze public financial dataset logs. Built a custom time-series "
            "forecasting model and anomalies detector in Python. Wrote core numerical computations in C to "
            "speed up processing of over 2 million transactions."
        ),
        "location": "Bengaluru, India",
    },
    {
        "title": "Finalist — Urban Analytics Hackathon",
        "organization": "Ministry of Urban Development, India",
        "type": "hackathon",
        "start_date": "Mar 2025",
        "end_date": None,
        "description": (
            "Developed a public transport route optimization dashboard. Integrated real-time GPS coordinates "
            "and used Python to analyze peak traffic bottleneck locations, providing routes with up to 18% "
            "lower average transit delay."
        ),
        "location": "New Delhi, India",
    },
]


def seed():
    db = SessionLocal()
    try:
        # Clear existing tables first to guarantee we reload clean data
        db.query(Project).delete()
        db.query(Skill).delete()
        db.query(Experience).delete()
        db.commit()

        if db.query(Project).count() == 0:
            db.add_all([Project(**p) for p in PROJECTS])

        if db.query(Skill).count() == 0:
            db.add_all([Skill(**s) for s in SKILLS])

        if db.query(Experience).count() == 0:
            db.add_all([Experience(**e) for e in EXPERIENCE])

        db.commit()
        print("[OK] Database seeded with Alwin Shabu's Data Analyst profile")
    finally:
        db.close()
