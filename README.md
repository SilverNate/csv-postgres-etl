# CSV to PostgreSQL ETL Pipeline

A simple ETL (Extract, Transform, Load) pipeline built with Python, PostgreSQL, Docker, and Pandas.

## Overview

This project demonstrates a basic data engineering workflow:

1. Extract data from a CSV file
2. Transform data by removing null values and duplicates
3. Load cleaned data into PostgreSQL

## Architecture

```text
CSV File
   │
   ▼
Extract Layer
   │
   ▼
Transform Layer
   │
   ▼
Load Layer
   │
   ▼
PostgreSQL
```

## Features

- CSV ingestion
- Data cleaning
- Duplicate handling
- PostgreSQL integration
- Dockerized database
- Logging
- Modular project structure

## Tech Stack

- Python 3.11
- Pandas
- PostgreSQL
- SQLAlchemy
- Docker
- Loguru

## Project Structure

```text
app/
├── config/
├── database/
├── extract/
├── transform/
├── load/
├── logger/
├── pipeline/
└── main.py

data/
logs/
tests/
```

## Run PostgreSQL

```bash
docker compose up -d
```

## Run ETL Pipeline

```bash
python -m app.main
```

## Sample Workflow

```text
customers.csv
    ↓
Read CSV
    ↓
Remove Null Values
    ↓
Remove Duplicates
    ↓
Load to PostgreSQL
```

## Future Improvements

- Scheduler
- Incremental loading
- API ingestion
- Data validation rules
- Monitoring dashboard



![alt text](image.png)