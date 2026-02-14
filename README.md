# Fashion Retail ETL Pipeline

ETL pipeline for fashion sales data using Apache Airflow and PostgreSQL.

## Setup

1. Create project structure:
```bash
mkdir -p dags scripts fashion_data sql logs
```

2. Add all files to respective folders

3. Start services:
```bash
docker-compose up -d
```

4. Access Airflow UI:
- URL: http://localhost:8080
- Username: airflow
- Password: airflow

5. Enable and trigger the DAG: `fashion_etl_pipeline`

## Project Structure
```
AIRFLOW-ETL-PIPELINE/
├── dags/fashion_etl_dag.py
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── fashion_data/raw_fashion_sales.csv
├── sql/create_tables.sql
├── docker-compose.yml
├── requirements.txt
└── .env
```

## Pipeline Flow

1. **Extract**: Read raw CSV data
2. **Transform**: Clean, standardize, calculate fields
3. **Load**: Insert into PostgreSQL

## Database

- Host: localhost
- Port: 5432
- Database: fashion_db
- User: airflow
- Password: airflow