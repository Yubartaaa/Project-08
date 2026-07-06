import logging
import pandas as pd

logger = logging.getLogger(__name__)

# Verifies that the transformed dataframe meets quality requirements
def validate_transform(df: pd.DataFrame) -> None:
    logger.info(f"Running quality checks...")
    
    assert len(df) > 0, "DataFrame is empty after merge and cleaning."
    assert df["session_id"].duplicated().sum() == 0, "Duplicate sessions found after merge."
    assert df["user_id"].isna().sum() == 0, "Null user_ids remain in the dataset."
    assert df["pages_count"].min() >= 0, "Found negative page counts."
    
    logger.info(f"All checks passed.")