# Ecommerce-sales-data-engineering-pipeline
End-to-End E-Commerce Sales Data Engineering Pipeline using Databricks, PySpark and Medallion Architecture.

🛒 E-Commerce Sales Data Engineering Pipeline

End-to-End Data Engineering & Business Intelligence | Databricks | PySpark | Medallion Architecture

📌 Project Overview
This project implements an end-to-end E-Commerce Sales Data Engineering Pipeline using Databricks and PySpark.

The objective is to ingest raw e-commerce sales data, clean and transform it, apply data quality validations, and generate business-ready analytical datasets.

The pipeline follows the Medallion Architecture, consisting of Bronze, Silver, and Gold layers. The processed data is used to build an interactive E-Commerce Sales Analytics Dashboard in Databricks.

🎯 Project Objectives
- Ingest raw e-commerce sales data.
- Transform and clean data using PySpark.
- Implement data quality checks and validation rules.
- Separate valid and rejected records.
- Create analytical Gold-layer datasets.
- Visualize sales performance through a Databricks dashboard.

🏗️ Architecture
The project follows the Medallion Architecture:

Bronze → Silver → Gold → Dashboard

1. Bronze Layer – Raw Data Ingestion
- Ingested raw e-commerce sales data.
- Used Databricks Auto Loader for ingestion.
- Stored raw records in Delta tables.
- Added ingestion timestamps and source file information.

2. Silver Layer – Data Cleaning & Transformation
- Removed unwanted spaces and standardized text fields.
- Handled blank and NULL values.
- Converted columns into appropriate data types.
- Created calculated order amount.
- Applied data quality validation rules.
- Separated valid and rejected records.

3. Gold Layer – Business Analytics
Created analytical datasets for:
- Delivered orders analysis.
- City-wise sales analysis.
- Category-wise sales analysis.
- Product-wise sales analysis.
- Payment method analysis.
- Order summary.
- Overall sales summary.

🛠️ Technologies Used
Technology| Purpose
Databricks| Data engineering platform
PySpark| Data transformation
Python| Pipeline development
SQL| Data analysis
Delta Lake| Data storage
Auto Loader| Data ingestion
Medallion Architecture| Data organization
Databricks AI/BI Dashboards| Data visualization

📊 Dashboard
The E-Commerce Sales Analytics Dashboard provides insights into:
- Overall sales performance.
- Product-wise revenue.
- Category-wise sales.
- City-wise sales.
- Payment method distribution.
- Order status and delivery performance.

Dashboard: ["https://dbc-41b12cd1-560a.cloud.databricks.com/dashboardsv3/01f2046abda71395a39ff08df5a2b0cf/published?o=7474655832662537"]

📸 Project Screenshots

### ETL Pipeline
![ETL Pipeline](screenshots/ETL_Pipeline.png)

### PySpark Implementation
![PySpark](screenshots/PySpark.png)

### Bronze Layer
![Bronze Layer](screenshots/Bronze_layer.png)

### Silver Layer
![Silver Layer](screenshots/Silver_layer.png)

### Gold Layer
![Gold Layer](screenshots/Gold_layer.png)

💡 Key Learning Outcomes
- Understanding end-to-end data engineering workflows.
- Implementing Medallion Architecture.
- Working with PySpark DataFrames.
- Performing data cleaning and validation.
- Creating Delta tables.
- Building analytical datasets.
- Developing dashboards for business insights.

🚀 Conclusion
This project demonstrates an end-to-end data engineering workflow using Databricks and PySpark, from raw data ingestion to business-ready analytics and dashboard development.

It provided practical experience in data processing, data quality management, analytical transformations and business intelligence.

👨‍💻 Author
Palukuri Vamshi Krishna
B.Tech – Computer Science Engineering
GitHub: "Vamshikrishna135" (https://github.com/Vamshikrishna135)
