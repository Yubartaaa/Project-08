# Decoding E-Commerce User Behavior

An automated end-to-end ETL pipeline built to answer whether returning users exhibit deeper content exploration than new users.

## Description

This project extracts, transforms, and loads e-commerce user behavior data to analyze the engagement patterns of returning users versus new users. By structuring a robust ETL pipeline, the system cleans behavior logs, validates them against business rules, stores them in a relational database, and outputs structured analytical datasets. Finally, a visualization suite allows stakeholders to inspect trends, content exploration depth, and user retention.

## Project Architecture

```
project08/
├── UTILS/                  # ETL Pipeline utility modules
│   ├── __init__.py
│   ├── extract.py          # Data extraction from sources
│   ├── transform.py        # Data cleaning and business logic transformation
│   ├── load.py             # Loading structured data into the database
│   └── validate.py         # Integrity and schema validation rules
├── logs/                   # Execution and debugging logs
├── outputs/                # Generated data outputs and reports
├── main.py                 # Main orchestration pipeline script
├── visualization.ipynb     # Jupyter notebook containing analytical visualizations
├── .gitignore              # Git ignore rules
└── requirements.txt        # Project dependencies
```

## Prerequisites

Before running the pipeline, ensure you have Python 3.8+ installed. You can install all project dependencies using `pip`:

```bash
pip install -r requirements.txt
```

## Execution Workflow

Follow these steps to run the ETL pipeline and view the visualization outputs:

1. **Run the ETL Pipeline**
   Execute the main pipeline orchestrator from the project root directory:
   ```bash
   python main.py
   ```
   This command triggers:
   * **Extraction** of raw behavior logs.
   * **Validation** of data integrity.
   * **Transformation** of e-commerce events (e.g. tracking session lengths and page views per user).
   * **Loading** of processed tables into the database.

2. **Access the Outputs & Logs**
   * Review execution logs in the `logs/` directory.
   * Retrieve processed data extracts or reports from the `outputs/` folder.

3. **Run Visualizations**
   Open the Jupyter Notebook `visualization.ipynb` to inspect analytical plots and comparative charts examining user engagement depth.
