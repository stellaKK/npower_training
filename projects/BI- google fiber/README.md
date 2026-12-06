# Google Fiber Customer Service Dashboard (BI Project)

## Overview
Google Fiber's customer service team wants to reduce repeat calls. When a customer calls again about the same problem, the first call probably didn't fix it.
In this project I built a dashboard that shows how often customers call back, so the team can find where they need to improve.

This project was completed as part of the Google Business Intelligence Professional Certificate.

**Live dashboard:** [View on Tableau Public](https://public.tableau.com/app/profile/stella.zhu4472/viz/project-google-fiber/Dashboard1)

## Project Steps

### 1. Planning: Stakeholder Needs into 3 Documents
I turned the stakeholders' requests into three planning documents:
- **Stakeholder Requirements Document**: the business problem, who the stakeholders are, and what they need to know
- **Project Requirements Document**: the project goals, deliverables, and success criteria
- **Strategy Document**: the dashboard plan, including the charts, metrics, and filters

### 2. Data Cleaning in BigQuery
- Loaded the 3 market datasets into Google BigQuery
- Cleaned the data with SQL
- Combined the 3 datasets into 1 table so all markets can be analyzed together

### 3. Dashboard in Tableau
- Exported the combined table from BigQuery
- Built an interactive dashboard in Tableau Public
- The dashboard shows repeat calls by market, problem type, and time period with slicers

## Tools Used
- **Google BigQuery** (SQL): data cleaning and merging
- **Tableau Public**: data visualization and dashboard
- **Microsoft Word**: planning documents
