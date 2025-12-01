# tests/test_analyzer.py
from src.rf_log_analyzer.parser import read_rf_csv
from src.rf_log_analyzer.analyzer import compute_kpis, detect_sudden_drops
def test_kpis_and_drop():
    df = read_rf_csv('data/sample_logs.csv')
    kpis = compute_kpis(df)
    assert 'rsrp' in kpis
    df2 = detect_sudden_drops(df, col='sinr', threshold_db=6.0)
    assert df2['sinr_drop_flag'].sum() >= 1