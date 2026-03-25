# 📊 E-Commerce Data Engineering Pipeline

## 🚀 Overview

This project implements an end-to-end data engineering pipeline that simulates an e-commerce analytics system. It covers data generation, ingestion, transformation, and visualization using modern tools.

The pipeline processes transactional data and generates business insights through an interactive dashboard.

---

## 🧠 Architecture
w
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

* **Python** – Data generation & incremental ingestion
* **BigQuery** – Data warehouse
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
├── sql/
│   ├── transformations.sql
│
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
pip install pandas faker
```

### 2. Generate data

```
python data_generator.py
```

### 3. Upload CSVs to BigQuery

* Create dataset: `ecommerce_dataset`
* Upload:

  * users.csv
  * products.csv
  * orders.csv

### 4. Run SQL transformations

Execute queries to create:

* fact_orders
* fact_orders_partitioned
* user_metrics
* daily_revenue
* top_products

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
🔗 Live Dashboard:  
[View Interactive Dashboard](https://lookerstudio.google.com/reporting/f1537e63-ada2-4396-82b4-4bbd5f83704e)

---

## 💡 Key Learnings

* Designed and implemented an end-to-end data pipeline
* Worked with cloud data warehouse (BigQuery)
* Applied data modeling and partitioning techniques
* Built analytics layer for business insights
* Simulated incremental data ingestion

---

## 🚀 Future Improvements

* Real-time streaming (Kafka / PubSub)
* Workflow orchestration (Airflow)
* Advanced data quality monitoring
* Deployment as automated pipeline

---

## 👨‍💻 Author

**Abhinav Rajesh**

* B.Tech CSE (Lovely Professional University)
* Data Engineering | BigQuery | MERN
* Aspiring to work in Japan 🇯🇵
