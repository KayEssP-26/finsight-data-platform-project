# finsight-data-platform-project

### End-to-End Fintech Data Intelligence Platform

FinSight is an end-to-end data engineering, analytics, and
machine learning project designed to analyze financial
transactions, generate business intelligence, and identify
potentially fraudulent transactions.

## Project Status

Under active development

## Run the Local Pipeline

The current MVP slice validates and normalizes the included development
fixture:

```bash
python run_pipeline.py
```

Use `--input` and `--output` to process another CSV or a directory containing
daily `.pkl` files using the same source schema. The full dataset can be kept
locally under `simulated-data-raw/data/` and remains ignored by Git.

Create the 20K-row development fixture from the downloaded dataset with:

```bash
python -m src.ingestion.create_sample simulated-data-raw/data data/sample/transactions_sample.csv
```

## Planned Architecture

Transaction Data  
↓  
Python ETL  
↓  
PostgreSQL  
↓  
dbt / SQL Analytics  
↓  
Power BI  
↓  
XGBoost Fraud Detection

## Planned Components

- Transaction data ingestion
- Data quality validation
- PostgreSQL data warehouse
- Dimensional data modeling
- SQL-based business analytics
- Power BI dashboards
- Fraud detection using XGBoost
- Model explainability using SHAP

## Tech Stack

Python • SQL • PostgreSQL • dbt • Power BI • XGBoost • SHAP

## Dataset

Transaction data will be based on the simulated financial
transaction dataset provided by the Fraud Detection Handbook.