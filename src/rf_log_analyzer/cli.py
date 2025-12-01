# src/rf_log_analyzer/cli.py
import argparse, os
from .parser import read_rf_csv  # keep as fallback
from .analyzer import compute_kpis, add_moving_averages, detect_sudden_drops, detect_mcs_downgrade, detect_neighbor_changes, detect_sustained_degradation
from .plotter import plot_time_series, plot_histogram
from .report_generator import write_json, write_html_report

# import parser factory
from .parsers import get_parser

def main(argv=None):
    p = argparse.ArgumentParser(description='RF Log Analyzer CLI')
    p.add_argument('--input', '-i', required=True, help='Input file path')
    p.add_argument('--format', '-f', default=None, help='Input format (srfg, qcat, tems, ...). If omitted, a generic CSV reader is used.')
    p.add_argument('--outdir', '-o', default='results', help='Output directory')
    p.add_argument('--ma-window', type=int, default=3)
    p.add_argument('--sinr-drop-threshold', type=float, default=6.0)
    args = p.parse_args(argv)

    # Load DataFrame using format-specific parser if specified
    if args.format:
        try:
            parser = get_parser(args.format)
            df = parser.load(args.input)
        except Exception as e:
            raise SystemExit(f"Failed to load with format='{args.format}': {e}")
    else:
        # fallback to the existing generic CSV reader
        df = read_rf_csv(args.input)

    # run analysis pipeline
    df = add_moving_averages(df, cols=['rsrp','sinr'], window=args.ma_window)
    df = detect_sudden_drops(df, col='sinr', threshold_db=args.sinr_drop_threshold)
    df = detect_mcs_downgrade(df, delta=2)
    df = detect_neighbor_changes(df)
    df = detect_sustained_degradation(df, col='sinr', window=4, drop_db=3.0)

    os.makedirs(args.outdir, exist_ok=True)
    png1 = plot_time_series(df, time_col='timestamp', out_png=f'{args.outdir}/time_series.png')
    png2 = plot_histogram(df, col='sinr', out_png=f'{args.outdir}/sinr_hist.png')
    kpis = compute_kpis(df)
    write_json(kpis, path=f'{args.outdir}/kpis.json')
    write_html_report(kpis, plots=[png1, png2], path=f'{args.outdir}/report.html')
    df.to_csv(f'{args.outdir}/annotated_logs.csv', index=False)
    print('Generated outputs in', args.outdir)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())