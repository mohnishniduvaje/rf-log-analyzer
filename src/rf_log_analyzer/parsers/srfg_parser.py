# src/rf_log_analyzer/parsers/srfg_parser.py
import pandas as pd
from .base_parser import BaseParser

# mapping for the SRFG dataset you uploaded (adjust if header differs)
SRFG_MAPPING = {
    "time": "timestamp",
    "lat": "lat",
    "long": "lon",
    "rsrp": "rsrp",
    "rsrq": "rsrq",
    "sinr": "sinr",
    "pci": "pci",
    "cell_id": "cellid",
    "speed": "speed_kmh",
    "datarate": "throughput",
    "technology": "rat"
}

class SRFGParser(BaseParser):
    def __init__(self, mapping=None):
        super().__init__(col_mapping=mapping or SRFG_MAPPING)

    def load(self, path: str) -> pd.DataFrame:
        # SRFG files are CSV with headers; use pandas read_csv; low_memory=False to avoid dtype warnings
        df = pd.read_csv(path, low_memory=False)
        # Apply mapping and normalization
        df = self.map_and_normalize(df)
        # If timestamp column is missing but there is a 'file' or 'line' column, user could implement custom logic;
        # for now, if timestamp is missing we'll fallback to index-based times (monotonic).
        if 'timestamp' not in df.columns:
            df['timestamp'] = pd.Timestamp.now() + pd.to_timedelta(df.index, unit='s')
        # sort by timestamp
        if 'timestamp' in df.columns:
            df = df.sort_values('timestamp').reset_index(drop=True)
        return df