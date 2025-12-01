# src/rf_log_analyzer/analyzer.py
from typing import Dict, Any
import pandas as pd

def compute_kpis(df: pd.DataFrame) -> Dict[str, Dict[str, Any]]:
    """Compute KPIs for common RF metrics."""
    metrics = {}
    for col in ['rsrp','rsrq','sinr','mcs','rssi']:
        if col in df.columns:
            s = df[col].dropna()
            metrics[col] = {
                'mean': float(s.mean()),
                'median': float(s.median()),
                'std': float(s.std()),
                'min': float(s.min()),
                'max': float(s.max()),
                'p5': float(s.quantile(0.05)),
                'p95': float(s.quantile(0.95)),
                'count': int(s.count())
            }
    return metrics

def add_moving_averages(df: pd.DataFrame, cols=['rsrp','sinr'], window:int=3) -> pd.DataFrame:
    """Add simple rolling averages for specified columns."""
    df = df.copy()
    for c in cols:
        if c in df.columns:
            df[f"{c}_ma{window}"] = df[c].rolling(window=window, min_periods=1).mean()
    return df

def detect_sudden_drops(df: pd.DataFrame, col:str='sinr', threshold_db:float=6.0) -> pd.DataFrame:
    """Detect sudden drops in a metric between consecutive rows."""
    df = df.copy()
    df[f"{col}_diff"] = df[col].diff().fillna(0)
    df[f"{col}_drop_flag"] = df[f"{col}_diff"] <= -threshold_db
    return df

def detect_mcs_downgrade(df: pd.DataFrame, delta:int=2) -> pd.DataFrame:
    """Flag MCS drops larger than delta between consecutive samples."""
    df = df.copy()
    if 'mcs' in df.columns:
        df["mcs_diff"] = df["mcs"].diff().fillna(0)
        df["mcs_downgrade"] = df["mcs_diff"] <= -delta
    else:
        df["mcs_downgrade"] = False
    return df

def detect_neighbor_changes(df: pd.DataFrame) -> pd.DataFrame:
    """Detect neighbor PCI or primary PCI changes."""
    df = df.copy()
    if "neighbor_pci" in df.columns:
        df["neighbor_change"] = df["neighbor_pci"] != df["neighbor_pci"].shift(1)
    else:
        df["neighbor_change"] = False
    df["pci_change"] = df["pci"] != df["pci"].shift(1)
    df["any_change"] = df["neighbor_change"] | df["pci_change"]
    return df

def detect_sustained_degradation(df: pd.DataFrame, col='sinr', window=4, drop_db=3.0) -> pd.DataFrame:
    """Flag sustained degradations using rolling-mean differences."""
    df = df.copy()
    if col not in df.columns:
        return df
    df[f"{col}_ma{window}"] = df[col].rolling(window=window, min_periods=1).mean()
    df[f"{col}_ma_diff"] = df[f"{col}_ma{window}"].diff().fillna(0)
    df[f"{col}_sustained_flag"] = df[f"{col}_ma_diff"] <= -drop_db
    return df