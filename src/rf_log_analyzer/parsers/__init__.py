# src/rf_log_analyzer/parsers/__init__.py
from .base_parser import BaseParser
from .srfg_parser import SRFGParser

__all__ = ["BaseParser", "SRFGParser"]

def get_parser(format_name: str):
    """Return a parser instance for a given format name."""
    fmt = (format_name or "").strip().lower()
    if fmt in ("srfg", "salzburg", "srfg-v1"):
        return SRFGParser()
    # placeholder for future parsers:
    # if fmt in ("qcat", "qxdm", "qcat-csv"):
    #     return QCATParser()
    raise ValueError(f"Unknown parser format: {format_name}")