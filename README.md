Media Analytics Dashboard

An end-to-end data analytics project built using Python, SQL Server, and Power BI.
The project simulates a digital media platform and analyzes user engagement, content performance, and advertising profitability.

🔹 Project Overview

Goal: Understand user behavior, content performance, and ad campaign profitability.

Scope: From synthetic data generation to ETL to interactive dashboard visualization.

Technologies Used:
Python | Pandas | Faker | pyodbc | SQL Server | Power BI

🔹 Data Pipeline
Python (generate_data.py)  --> CSV Files  --> Python (import_csv_to_sql.py)
        --> SQL Server Database --> SQL Queries & KPIs --> Power BI Dashboard

Synthetic Data Generation:

Generate random datasets for sessions, content, page interactions, and ad campaigns.

Libraries used: pandas, numpy, faker, random

ETL to SQL Server:

Load CSV datasets into SQL Server using a Python ETL script.

Handle NaN → NULL conversion, explicit type casting, and primary key constraints.

SQL Analytics:

SQL queries calculate key metrics (KPIs) for user engagement and ad performance.

Examples: Total Sessions, Bounce Rate, Average Session Duration, Campaign Profitability.

Visualization in Power BI:

Interactive dashboard to explore trends and KPIs by category, traffic source, device, and country.

🔹 Project Structure
media-analytics-dashboard/
│
├── data/
│   ├── sessions.csv
│   ├── content.csv
│   ├── page_interactions.csv
│   └── ad_campaigns.csv
│
├── python/
│   ├── generate_data.py
│   └── import_csv_to_sql.py
│
├── sql/
│   ├── create_tables.sql
│   └── analytics_queries.sql
│
├── powerbi/
│   └── media_analytics_dashboard.pbix
│
└── README.md

🔹 Key Metrics / KPIs

Total Sessions – Total number of user sessions

Total Page Views – Sum of all page interactions

Average Session Duration – Average time users spend per session

Bounce Rate – % of single-page sessions

Campaign Profitability – Revenue vs Cost per ad campaign

Traffic Source Analysis – Organic, Direct, Referral, Social, Email

Device & Country Distribution – Device types and geographic insights

🔹 How to Run

Generate Data

cd python
python generate_data.py

CSV files will be saved in the data/ folder.

Load Data into SQL Server

python import_csv_to_sql.py

Make sure SQL Server database MediaAnalytics exists.
Update database connection string if needed.

Open Power BI Dashboard

Open powerbi/media_analytics_dashboard.pbix

Connect to SQL Server or use imported CSV files.

🔹 Professional Notes

The ETL script respects foreign key constraints:

Delete dependent tables first (PageInteractions, AdCampaign) before main tables (Sessions, Content).

All scripts are portable with relative paths (../data/...) for GitHub-friendly structure.

Designed following real-world data analytics pipeline principles.
