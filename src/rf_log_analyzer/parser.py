# src/rf_log_analyzer/parser.py
from typing import Optional, Dict
import pandas as pd
from .utils import ensure_numeric, map_columns

DEFAULT_COLS = ['timestamp','rsrp','rsrq','sinr','pci','mcs','rssi','speed_kmh','cellid','neighbor_pci']

def read_rf_csv(path: str, time_col: str='timestamp', parse_dates: bool=True, col_mapping: Optional[Dict[str,str]] = None) -> pd.DataFrame:
    """Read RF CSV, parse dates, map columns and ensure numeric types."""
    df = pd.read_csv(path, comment='#')
    if col_mapping:
        df = map_columns(df, col_mapping)
    if parse_dates and time_col in df.columns:
        df[time_col] = pd.to_datetime(df[time_col], errors='coerce')
        # If reading produced integers (epoch ns) convert explicitly
        if df[time_col].dtype.name.startswith('int'):
            df[time_col] = pd.to_datetime(df[time_col], unit='ns', errors='coerce')
    df = df.sort_values(time_col).reset_index(drop=True)
    df = ensure_numeric(df, [c for c in DEFAULT_COLS if c in df.columns])
    return df
