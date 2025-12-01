# src/rf_log_analyzer/parsers/base_parser.py
from typing import Dict
import pandas as pd

class BaseParser:
    """Base parser interface. Subclass for specific dataset formats."""
    def __init__(self, col_mapping: Dict[str,str] = None):
        self.col_mapping = col_mapping or {}

    def load(self, path: str) -> pd.DataFrame:
        """Load the raw file into a DataFrame. Must be implemented by subclass."""
        raise NotImplementedError

    def map_and_normalize(self, df: pd.DataFrame) -> pd.DataFrame:
        """Apply mapping, parse timestamps and coerce numeric types to match analyzer schema.

        This enforces common column names:
        timestamp, lat, lon, rsrp, rsrq, sinr, pci, mcs, rssi, speed_kmh, cellid, throughput, rat
        """
        # rename columns if mapping provided
        if self.col_mapping:
            df = df.rename(columns={k:v for k,v in self.col_mapping.items() if k in df.columns}).copy()

        # normalize timestamp
        if 'timestamp' in df.columns:
            df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
        # latitude / longitude
        for c in ('lat', 'lon'):
            if c in df.columns:
                df[c] = pd.to_numeric(df[c], errors='coerce')
        # numeric conversions for known KPI columns
        numeric_cols = ['rsrp', 'rsrq', 'sinr', 'pci', 'mcs', 'rssi', 'speed_kmh', 'throughput']
        for c in numeric_cols:
            if c in df.columns:
                df[c] = pd.to_numeric(df[c], errors='coerce')
        return df