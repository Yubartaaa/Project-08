import logging
import pandas as pd
from pathlib import Path

logger = logging.getLogger(__name__)

# Saves the cleaned and transformed dataframe to a csv file
def load_csv(df: pd.DataFrame, output_path: Path) -> None:
    logger.info(f"Preparing to save data to {output_path}...")
    
    try:
        # 1. Ensure the parent directory actually exists
        # parents=True creates intermediate folders if missing
        # exist_ok=True prevents an error if the folder is already there
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 2. Save the file
        # index=False prevents pandas from writing the row numbers as a new column
        df.to_csv(output_path, index=False)
        
        logger.info(f"Success! {len(df):,} rows successfully written to {output_path.name}")
        
    except PermissionError:
        logger.error(f"Permission denied. Make sure the file '{output_path.name}' is not open in another program.")
        raise

    except Exception as e:
        logger.error(f"An unexpected error occurred during the load stage: {e}")
        raise