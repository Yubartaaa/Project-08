import logging
import pandas as pd
from sqlalchemy import create_engine, inspect, exc

logger = logging.getLogger(__name__)

# Connects to database, discovers to all tables, extracts each one into a dictionary of dataframes
def extract_all_tables(connection_string: str) -> dict:
    logger.info("Initializing engine connection for full extraction...")
    
    # Create empty dictionary
    extracted_data = {}
    
    try:
        engine = create_engine(connection_string)
        
        # 1. Create an inspector to scout the database structure
        inspector = inspect(engine)
        table_names = inspector.get_table_names()
        
        # Safety check in case the database is completely empty
        if not table_names:
            logger.info("[WARNING] Connected successfully, but no tables were found.")
            return extracted_data
            
        logger.info(f"Found {len(table_names)} tables: {table_names}")
        
        # 2. Loop through the list of table names and extract them
        for table in table_names:
            logger.info(f"Reading table: '{table}'...")
            
            # pd.read_sql_table is specifically designed to safely grab entire tables
            df = pd.read_sql_table(table, con=engine) 
            extracted_data[table] = df
            
            logger.info(f"  -> {len(df):,} rows extracted.")

        # Return all tables    
        logger.info(f"Success! All {len(table_names)} tables extracted.")
        return extracted_data
    
    except exc.OperationalError as e:
        logger.error(f"Database connection refused or timed out.")
        print(f"Details: {e}")
        raise 

    except exc.ProgrammingError as e:
        logger.error(f"SQL Query is invalid. Check syntax or database schema.")
        print(f"Details: {e}")
        raise 

    except Exception as e:
        logger.error(f"An unexpected error occurred during extraction: {e}")
        raise

