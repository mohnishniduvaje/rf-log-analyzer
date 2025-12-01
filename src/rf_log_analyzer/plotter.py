# src/rf_log_analyzer/plotter.py
import matplotlib.pyplot as plt
from matplotlib.dates import DateFormatter
import pandas as pd

def plot_time_series(df: pd.DataFrame, time_col='timestamp', out_png='results/time_series.png') -> str:
    fig, axes = plt.subplots(2,1, figsize=(12,8), sharex=True)
    ax1, ax2 = axes
    ax1.plot(df[time_col], df['rsrp'], label='RSRP (dBm)')
    for col in df.columns:
        if col.startswith('rsrp_ma'):
            ax1.plot(df[time_col], df[col], linestyle='--', label=col)
    ax1.scatter(df.loc[df.get('pci_change', False), time_col], df.loc[df.get('pci_change', False), 'rsrp'], color='red', label='PCI change')
    ax1.set_ylabel('RSRP (dBm)')
    ax1.legend(); ax1.grid(True, ls='--', alpha=0.4)

    ax2.plot(df[time_col], df['sinr'], label='SINR (dB)')
    if 'sinr_drop_flag' in df.columns:
        ax2.scatter(df.loc[df['sinr_drop_flag'], time_col], df.loc[df['sinr_drop_flag'], 'sinr'], color='orange', label='SINR drop')
    ax2.set_ylabel('SINR (dB)'); ax2.set_xlabel('Time')
    ax2.legend(); ax2.grid(True, ls='--', alpha=0.4)

    ax2.xaxis.set_major_formatter(DateFormatter('%H:%M:%S'))
    plt.tight_layout()
    fig.savefig(out_png)
    plt.close(fig)
    return out_png

def plot_histogram(df: pd.DataFrame, col='sinr', out_png='results/sinr_hist.png') -> str:
    fig, ax = plt.subplots(figsize=(6,4))
    ax.hist(df[col].dropna(), bins=15)
    ax.set_xlabel(f'{col.upper()} (dB)'); ax.set_ylabel('Count')
    ax.set_title(f'{col.upper()} Distribution')
    plt.tight_layout()
    fig.savefig(out_png)
    plt.close(fig)
    return out_png