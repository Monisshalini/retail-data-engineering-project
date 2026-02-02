# 🛒 Retail Sales Data Engineering Project

## 📌 Project Overview
This project demonstrates an end-to-end **Data Engineering pipeline** that processes raw retail sales data, performs ETL transformations, loads the cleaned data into PostgreSQL, and builds an interactive Power BI dashboard for business insights.

The objective is to simulate a **real-world production analytics workflow** used in companies.

It covers:
- Data ingestion
- Data cleaning
- Database loading
- SQL transformations
- Business KPIs
- Interactive dashboard creation

---

## 🚀 Architecture

Raw CSV → Python ETL → PostgreSQL → Power BI Dashboard

---

## 🧰 Tech Stack

- PostgreSQL (Database)
- Python (ETL & cleaning)
- SQL
- Power BI (Visualization)
- pgAdmin
- CSV datasets

---

## 📂 Project Structure

Retail-Data-Engineering-Project/
│
├── data/
│   ├── raw_sales.csv
│   ├── clean_sales.csv
│
├── etl/
│   ├── clean_data.py
│
├── sql/
│   ├── create_tables.sql
│   ├── load_data.sql
│
├── powerbi/
│   ├── retail_dashboard.pbix
│
└── README.md

---

## ⚙️ Step-by-Step Implementation

### 1️⃣ Data Collection
- Raw retail sales dataset stored as CSV
- Contains:
  - orders
  - customers
  - products
  - region
  - sales
  - cost
  - profit

---

### 2️⃣ ETL (Python)
- Removed null values
- Fixed datatypes
- Calculated profit
- Generated clean dataset
- Exported to `clean_sales.csv`

Run:
```
python etl/clean_data.py
```

---

### 3️⃣ Database (PostgreSQL)

### Create table
Run:
```
sql/create_tables.sql
```

### Load data
Use pgAdmin Import OR:
```
sql/load_data.sql
```

Verify:
```sql
SELECT COUNT(*) FROM sales;
```

---

### 4️⃣ SQL Transformations
Created:
- KPIs
- Aggregations
- Region wise analysis
- Customer wise analysis
- Profit metrics

Examples:
```sql
SELECT region, SUM(sales)
FROM sales
GROUP BY region;
```

---

### 5️⃣ Power BI Dashboard

Built interactive dashboard with:

✅ KPI Cards  
✅ Sales trend over time  
✅ Region performance  
✅ Top customers  
✅ Date slicer  
✅ Drill-through page  
✅ Dynamic titles  
✅ Conditional formatting  
✅ Trend arrows  

Insights:
- Top performing customer
- Region wise revenue
- Profit margins
- Sales trends

---

## 📊 Key Features

- End-to-end ETL pipeline
- Clean data engineering workflow
- Database modeling
- SQL analytics
- Interactive dashboard
- Business KPIs

---

## ▶️ How to Run This Project

### Step 1 — Install tools
- PostgreSQL
- pgAdmin
- Python
- Power BI Desktop

### Step 2 — Run ETL
```
python etl/clean_data.py
```

### Step 3 — Create table
Run `create_tables.sql`

### Step 4 — Import CSV into PostgreSQL
Use pgAdmin Import

### Step 5 — Open Power BI
Open `.pbix` file

---

## 🧠 Skills Demonstrated

- Data Engineering
- ETL pipelines
- Python scripting
- SQL querying
- PostgreSQL
- Data modeling
- Power BI dashboards
- Business analytics

---

## 📈 Sample Business Questions Answered

- Which region generates highest revenue?
- Who is the top customer?
- How does sales trend over time?
- What is the overall profit margin?

---

## 👩‍💻 Author

Monisshalini  
Built as a hands-on portfolio project

---

