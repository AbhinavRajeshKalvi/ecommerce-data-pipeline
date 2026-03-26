# 📊 E-Commerce Data Engineering Pipeline

## 🚀 Overview

This project implements a fully automated end-to-end data engineering pipeline that simulates an e-commerce analytics system. It covers data generation, incremental ingestion, transformation, and visualization using modern cloud tools.

The pipeline can be executed with a single command and automatically updates analytical tables and dashboards.

---

## 🧠 Architecture

```
                +----------------------+
                |   Python Script      |
                | (Data Generator)     |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |     BigQuery         |
                |  (Raw Tables)        |
                | users, products,     |
                | orders               |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |   SQL Transform      |
                | fact_orders          |
                | user_metrics         |
                | daily_revenue        |
                | top_products         |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |   Looker Studio      |
                |   Dashboard          |
                +----------------------+
```

---

## 🛠️ Tech Stack

* **Python** – Data generation, incremental ingestion, pipeline automation
* **BigQuery** – Cloud data warehouse
* **SQL** – Data transformation & modeling
* **Looker Studio** – Data visualization
* **Pandas, Faker** – Synthetic data generation

---

## 📂 Project Structure

```
ecommerce-data-pipeline/
│
├── data/
│   ├── users.csv
│   ├── products.csv
│   ├── orders.csv
│
├── data_generator.py
├── assets/
│   └── dashboard.png
└── README.md
```

---

## ⚙️ Features

### ✅ Data Generation

* Synthetic users, products, and orders data
* Realistic distributions using Faker

### 🔄 Incremental Data Loading

* New orders are appended on each run
* Simulates real-world batch data ingestion

### ⚙️ Pipeline Automation

* Automatically creates BigQuery dataset if not exists
* Uploads CSV data to BigQuery tables using Python client
* Executes SQL transformations programmatically
* Runs full pipeline end-to-end with a single command

### 🧹 Data Quality Checks

* Filters invalid data (null values, incorrect quantities)
* Ensures clean and reliable analytics

### 🏗️ Data Modeling

* Fact table: `fact_orders`
* Partitioned table: `fact_orders_partitioned`
* Aggregated tables:

  * `user_metrics`
  * `daily_revenue`
  * `top_products`

### 📊 Analytics Dashboard

* Revenue trends over time
* Top products by revenue
* Customer-level insights
* KPI metrics (Revenue, Orders, Avg Order Value)

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install pandas faker google-cloud-bigquery
```

### 2. Set up credentials

Set environment variable:

**Windows (PowerShell):**

```
$env:GOOGLE_APPLICATION_CREDENTIALS="path\to\your-key.json"
```

---

### 3. Run full pipeline

```
python data_generator.py
```

This will:

* Generate synthetic data
* Perform incremental ingestion
* Upload data to BigQuery
* Execute SQL transformations
* Update analytical tables

---

## 🔄 Pipeline Flow

1. Generate synthetic data (Python)
2. Incrementally ingest new data
3. Upload data to BigQuery
4. Transform data using SQL
5. Visualize insights in Looker Studio

---

## 📈 Dashboard

📌 Includes:

* Total Revenue
* Total Orders
* Average Order Value
* Revenue over time
* Top products
* Top users

📸 Dashboard Preview:

<img src="assets/dashboard.png" width="800"/>

🔗 Live Dashboard:
[View Interactive Dashboard](https://lookerstudio.google.com/reporting/f1537e63-ada2-4396-82b4-4bbd5f83704e)

---

## 💡 Key Learnings

* Designed and automated an end-to-end data pipeline
* Implemented incremental data ingestion
* Programmatically managed BigQuery datasets and tables
* Applied data modeling and partitioning techniques
* Built analytics layer for business insights

---

## 👨‍💻 Author

**Abhinav Rajesh**
