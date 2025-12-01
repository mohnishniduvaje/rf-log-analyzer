# src/rf_log_analyzer/utils.py
from typing import List, Dict
import pandas as pd

def ensure_numeric(df: pd.DataFrame, cols: List[str]) -> pd.DataFrame:
    """Convert columns to numeric types except timestamp."""
    for c in cols:
        if c in df.columns and c != 'timestamp':
            df[c] = pd.to_numeric(df[c], errors='coerce')
    return df

def map_columns(df: pd.DataFrame, mapping: Dict[str,str]) -> pd.DataFrame:
    """Rename columns according to mapping dict."""
    return df.rename(columns=mapping)