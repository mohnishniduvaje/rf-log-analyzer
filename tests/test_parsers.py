# tests/test_parsers.py
from rf_log_analyzer.parsers import get_parser

def test_srfg_parser_load():
    p = get_parser("srfg")
    df = p.load("data/SRFG-v1.csv")
    assert not df.empty
    assert 'timestamp' in df.columns
    assert 'rsrp' in df.columns
    assert 'sinr' in df.columns