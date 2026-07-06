import logging
import pandas as pd
from UTILS.validate import validate_transform

logger = logging.getLogger(__name__)

# Cleans and merges the 'analytics' and 'users' tables 
# (using two sources from the platform to answer research question)
# Researh Question: ⁠Do returning users explore more content than new users?
def transform_all(sources: dict) -> pd.DataFrame:
    logger.info(f"Starting data transformation...")

    # 1. Verify the tables exist in the dictionary
    try:
        users_df = sources["users"].copy()
        analytics_df = sources["analytics"].copy()
    except KeyError as e:
        logger.error(f"A required table is missing from the database extraction: {e}")
        raise

    # 2. Transform the data and catch missing columns
    try:
        # ==========================================
        # CLEAN SOURCE 1: Users
        # ==========================================
        # Ensure IDs are numeric and registration date is a proper datetime object
        users_df["id"] = pd.to_numeric(users_df["id"], errors="coerce")
        users_df["created_at"] = pd.to_datetime(users_df["created_at"], errors="coerce")

        # Drop corrupted rows where the user ID is missing
        users_df = users_df.dropna(subset=["id"]) 
        
        # Rename 'id' to 'user_id' so it matches the analytics table for the merge
        # Rename 'created_at' to 'registration_date' to unmatch the analytics table (different information)
        users_df = users_df.rename(columns={
            "id": "user_id",
            "created_at": "registration_date"
        })

        # ==========================================
        # CLEAN SOURCE 2: Analytics
        # ==========================================
        # Ensure the target indicators are numeric to allow for math/aggregations
        analytics_df["user_id"] = pd.to_numeric(analytics_df["user_id"], errors="coerce")
        analytics_df["pages_count"] = pd.to_numeric(analytics_df["pages_count"], errors="coerce").fillna(0)
        analytics_df["categories_count"] = pd.to_numeric(analytics_df["categories_count"], errors="coerce").fillna(0)
        analytics_df["is_returning_user"] = analytics_df["is_returning_user"].astype(bool)

        # Drop sessions that are unlinked to a user
        analytics_df = analytics_df.dropna(subset=["user_id", "session_id"])

        # ==========================================
        # INTEGRATE (The Merge)
        # ==========================================
        df_merged = analytics_df.merge(
            users_df[["user_id", "registration_date"]], 
            on="user_id", 
            how="inner" # Inner ensures to only keep analytics that have a valid registered user
        )

        # ==========================================
        # CALCULATE RELEVANT INDICATORS
        # ==========================================
        # Add a custom indicator that sums up total exploration actions per session
        df_merged["exploration_interactions"] = df_merged["pages_count"] + df_merged["categories_count"]

        # Validate the final structure
        validate_transform(df_merged)

        logger.info(f"Success! {len(df_merged):,} rows ready for analysis.")
        
        # Filter down to the exact columns needed for the final output
        final_columns = [
            "session_id", 
            "user_id", 
            "registration_date", 
            "created_at", 
            "is_returning_user", 
            "session_count", 
            "pages_count", 
            "categories_count", 
            "exploration_interactions"
        ]
        
        return df_merged[final_columns]

    except KeyError as e:
        # This catches any missing columns during the transformation process
        logger.error(f"Transform failed. A required column is missing: {e}")
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred during transformation: {e}")
        raise
