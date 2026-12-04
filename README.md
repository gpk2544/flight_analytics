# ✈️ Flight Analytics | Airline & Airport Performance Dashboard

### End-to-End Data Analytics Project | Python, MySQL, SQL & Dash

An end-to-end data analytics project analyzing **5.8 million US flight records from 2015** to understand airline performance, airport operations, flight delays, cancellations, and route-level trends.

The project combines MySQL for data storage and SQL-based analytical processing with Python Dash and Plotly to build an interactive multi-page dashboard.

---

## 🌐 GitHub Repository

**GitHub:** [gpk2544/flight_analytics](https://github.com/gpk2544/flight_analytics)

---

## 🎬 Dashboard Demo

![Flight Analytics Dashboard](flight_analytics.gif)

---

## 📂 Project Structure

```text
flight_analytics/
│
├── assets/
│
├── dashboards/
│
├── sql/
│
├── flight_analytics.gif
├── app.py
├── database.py
├── requirements.txt
└── README.md
```

---

## 📌 Project Overview

Flight delays and cancellations are important indicators of airline operational efficiency. This project explores flight operations across the United States during 2015 to identify performance patterns across airlines, airports, routes, and time periods.

The analysis is organized into seven dashboard sections:

1. **Executive Overview:** Overall flight statistics and key performance indicators.
2. **Airline Analysis:** Comparison of airline performance, delay rates, and cancellations.
3. **Airport Analysis:** Airport traffic, delays, and operational performance.
4. **Route Analysis:** Flight volume and performance across different routes.
5. **Time-Based Risk Analysis:** Delay patterns across months, days, and hours.
6. **Delay Cause Analysis:** Analysis of different contributors to flight delays.
7. **Cancellation Analysis:** Cancellation patterns across airlines, airports, and time periods.

---

## 📊 Key Performance Indicators

| Metric | Value |
|---|---:|
| Total Flight Records | 5,819,079 |
| Operating Flights | 5,729,195 |
| Airlines Analyzed | 14 |
| Delayed Flights | 1,023,498 |
| Delay Rate | 17.86% |
| Cancelled Flights | 89,884 |
| Cancellation Rate | 1.54% |
| On-Time Flights | 4,705,697 |
| Average Arrival Delay | 4.40 minutes |

*Delay classification: Flights with arrival delays exceeding 15 minutes are considered delayed.*

---

## 🏗️ Project Architecture

```text
Raw Flight Dataset
        |
        ▼
   MySQL Database
        |
        ▼
 SQL Queries & Views
        |
        ▼
 Python Database Layer
        |
        ▼
 Analytical Data Retrieval
        |
        ▼
  Dash + Plotly
        |
        ▼
 Interactive Dashboard
```

**Database Processing:** MySQL handles the analytical queries, aggregations, and business logic through tables and views.

**Python Integration:** Python connects to MySQL and retrieves the processed results for dashboard presentation.

**Visualization:** Dash and Plotly provide interactive charts, KPI summaries, and dynamic filters.

A key design decision was to keep analytical definitions and business logic primarily within MySQL rather than duplicating them in Python.

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Database | MySQL |
| Query Language | SQL |
| Data Processing | Pandas |
| Dashboard Framework | Dash |
| Visualization | Plotly |
| Database Connectivity | MySQL Connector |
| Development Tools | VS Code, MySQL Workbench |

---

## 📚 Dataset

**Dataset Name:** Flight Delays and Cancellations (2015)

**Source:** US Department of Transportation (US DOT)

**Download:** [Flight Delays Dataset on Kaggle](https://www.kaggle.com/datasets/usdot/flight-delays)

The dataset contains flight records for 2015, covering:

- **Flights:** Scheduled and actual departure and arrival information.
- **Airlines:** Airline identifiers and flight operations.
- **Airports:** Origin and destination airport details.
- **Delays:** Departure delays, arrival delays, and different delay causes.
- **Cancellations:** Cancellation status and cancellation reasons.

The original dataset contains approximately **5.8 million flight records** and was used as the primary data source for the project's SQL analysis and dashboard.

---

## ⚙️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/gpk2544/flight_analytics.git
cd flight_analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure MySQL

- Start MySQL Server.
- Create a database named `flight_analytics`.
- Import the flight dataset.
- Execute the SQL scripts in the `sql/` directory.
- Configure the database credentials in `database.py`.

### 5. Run the application

```bash
python app.py
```

Open the dashboard at:

`http://127.0.0.1:8050`

---

## 🎯 Skills Demonstrated

- **SQL:** Joins, aggregations, conditional logic, filtering, and analytical views.
- **Python:** Pandas, database connectivity, and application development.
- **MySQL:** Database management and SQL-based business logic.
- **Data Visualization:** Interactive dashboards, Plotly charts, and KPI design.
- **Business Analytics:** Airline performance analysis, operational trends, and delay analysis.

---

## 💡 Key Insights

- Approximately 17.86% of operating flights experienced arrival delays exceeding 15 minutes.
- The average arrival delay across the dataset was approximately 4.40 minutes.
- Flight cancellations accounted for approximately 1.54% of all recorded flights.
- Flight performance varied across airlines, airports, routes, and time periods.

The dashboard helps explore these patterns through interactive filters and visual comparisons.

---

## 👨‍💻 Project Information

| Detail | Description |
|---|---|
| Project Name | Flight Analytics |
| Project Type | End-to-End Data Analytics Project |
| Domain | Aviation Analytics |
| Dataset | [US DOT Flight Delays (2015)](https://www.kaggle.com/datasets/usdot/flight-delays) |
| Dataset Size | 5.8 Million+ Records |
| Database | MySQL |
| Programming Language | Python |
| Dashboard | Dash & Plotly |
| Primary Focus | SQL Analytics & Data Visualization |

This project demonstrates an end-to-end analytics workflow, from managing a large dataset and implementing SQL-based business logic to developing interactive dashboards that turn raw flight data into meaningful operational insights.
