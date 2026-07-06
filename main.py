import os
import logging
from pathlib import Path

# Import custom modular functions
from UTILS.extract import extract_all_tables
from UTILS.transform import transform_all
from UTILS.load import load_csv


# ==========================================
# PATH & LOGGING CONFIGURATION
# ==========================================
# Get the absolute path to the directory where this script lives
BASE_DIR = Path(__file__).parent

# 1. Define where the log file should go
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "pipeline.log"

# 2. Automatically create the 'logs' folder if it doesn't exist yet
LOG_DIR.mkdir(parents=True, exist_ok=True)

# 3. Configure the logger
logging.basicConfig(
    level=logging.INFO, # Capture general info, warnings, and errors
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE), # Saves everything to your log file
        logging.StreamHandler()        # Keeps printing to your terminal terminal too!
    ]
)

# Initialize the master logger for main.py
logger = logging.getLogger(__name__)


# ==========================================
# GLOBAL CONFIGURATION
# ==========================================
# Database configuration to our platform DB connection
db_url = "postgresql://neondb_owner:npg_pHE3QuTY9itV@ep-calm-star-ai49pl88.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require"

# Define exactly where the final output should be saved
OUTPUT_FILE = BASE_DIR / "outputs" / "user_exploration_report.csv"


# ==========================================
# ORCHESTRATOR
# ==========================================
# Executes the complete ETL workflow.
def run_pipeline():
    logger.info(f"=== Pipeline Started ===")
    
    try:
        # 1. EXTRACT: Pull all tables from the database
        db_tables = extract_all_tables(connection_string=db_url)
        
        # 2. TRANSFORM: Clean, merge, and validate the specific tables we need
        clean_data = transform_all(db_tables)
        
        # 3. LOAD: Persist the final dataset to a file
        load_csv(clean_data, output_path=OUTPUT_FILE)
        
        logger.info("=== Pipeline Completed Successfully ===")
        
    except Exception as e:
        logger.error(f"=== Pipeline Failed: Check the logs above for details. ===")

if __name__ == "__main__":
    run_pipeline()