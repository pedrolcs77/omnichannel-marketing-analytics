# 📈 Omnichannel Marketing Analytics | ROI Optimization

![Dashboard Cover](dashboard_cover.jpg)

## 📌 Project Overview
This project simulates a high-level marketing scenario for a company managing a **$40M+ quarterly ad budget** across Google Ads, Facebook, Instagram, and TikTok.

The goal was to move from "gut feeling" to data-driven decision-making, identifying exactly which campaigns were profitable (Scale) and which were bleeding money (Stop).

## 🛠️ Tech Stack
* **Python (Pandas & NumPy):** ETL process, data cleaning, and business logic automation (Rule-based tagging).
* **SQL (SQLite):** Data aggregation and advanced querying for performance analysis.
* **Power BI:** Executive dashboard design with DAX measures and interactive filtering.
* **VS Code & DBeaver:** Development environment.

## 🚀 Key Features
1.  **Automated "Action Engine":** A Python script that automatically tags campaigns based on ROAS (Return on Ad Spend):
    * 🟢 **Scale:** ROAS > 4.0
    * 🟡 **Optimize:** ROAS between 1.0 and 4.0
    * 🔴 **Stop:** ROAS < 1.0
2.  **Financial Integrity:** Handling currency conversion and regional formatting (Millions/Thousands) for executive reporting.
3.  **SQL Logic:** Using `CASE WHEN` statements directly in the query to segment performance tiers.

## 📊 Business Insights
* **Google Ads** is the top performer with an average ROAS of **9.8x**.
* **TikTok Ads** showed potential for volume but lower efficiency, requiring optimization.
* The automated script identified **$5.2M in potential savings** by pausing underperforming campaigns immediately.

## 📂 Project Structure
* `1_data_cleaning.py`: The ETL script containing the business logic.
* `2_database_analysis.py`: Script to load data into SQL and run queries.
* `marketing_analytics.pbix`: The Power BI Dashboard file.
* `analysis_query.sql`: The raw SQL queries used.

---
*Developed by [Pedro Lucas Lopes Souza](https://www.linkedin.com/in/pedro-lucas-lopes-souza/)*
