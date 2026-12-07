# Cyclistic Bike-Share Dashboard (BI Project)

## Overview
Cyclistic is a bike-share company in New York City. Its Customer Growth Team is planning for next year and wants to know how customers use the bikes: which stations are busiest, when people ride, and how weather affects demand. In this project I built a dashboard to answer these questions.

This project was completed as part of the Google Business Intelligence Professional Certificate.

**Dashboard (Power BI):** In progress

## Data Source
This project uses 3 real, public datasets from Google Cloud Marketplace:

| Dataset | What it adds |
|---------|-------------|
| [NYC Citi Bike Trips](https://console.cloud.google.com/marketplace/details/city-of-new-york/nyc-citi-bike) | Bike trips: start/end time, stations, user type |
| [NOAA GSOD (Global Surface Summary of the Day)](https://console.cloud.google.com/marketplace/details/noaa-public/gsod) | Daily weather: temperature, wind, rain |
| [Census Bureau US Boundaries](https://console.cloud.google.com/marketplace/product/united-states-census-bureau/us-geographic-boundaries) | Zip codes, to group stations by area |

## Project Steps

### 1. Planning: Stakeholder Needs into 3 Documents
- **Stakeholder Requirements Document**: the business questions and what stakeholders need
- **Project Requirements Document**: priorities, success criteria, privacy, and a 6-week timeline
- **Strategy Document**: dashboard plan with 8 charts, filters, and metrics

### 2. Data Extraction in BigQuery
- Used SQL to join the bike trip, weather, and location data
- Selected only the columns needed for the dashboard
- Output 1 final dataset: **2,234,889 rows, 14 columns**

### 3. Data Cleaning in Python
Using `pandas` (see `data_cleaning.py`):
- Inspected data types, summary statistics, and null values
- Converted date columns to the correct date type
- Checked that no trip ends before it starts
- Removed duplicate rows
- Removed rows with the placeholder wind speed value 999.9
- Exported the clean data as a CSV file for Power BI

### 4. Dashboard in Power BI (in progress)
Planned charts:
- Subscribers vs. one-time customers
- Trips by starting station (map)
- Popular destinations by total trip minutes
- Summer 2015 trends and year-over-year growth
- Station congestion (bikes in vs. out)
- Peak usage by time of day, season, and weather

## Tools Used
- **Google BigQuery** (SQL): extracting and joining public datasets
- **Python** (pandas): data inspection and cleaning
- **Power BI**: dashboard
