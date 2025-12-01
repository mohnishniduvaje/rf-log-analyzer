RF Log Analyzer



A modular Python toolkit for analyzing LTE/5G RF logs, computing KPIs, detecting anomalies, and generating automated reports.



------------------------------



Overview



RF Log Analyzer is a Python-based wireless analytics toolkit designed for RF Engineers



You can parse logs, extract KPIs, detect anomalies (interference, drops, PCI flips), and automatically generate visual reports.



------------------------------



Features



1. Log Parsing



* Generic CSV parser
* Modular, plug-in parsers under parsers/
* Built-in support for: SRFG Dataset Parser (custom mapping included)
* Timestamp normalization, numeric cleanup, schema alignment





2\. KPI Extraction



* RSRP / RSRQ / SINR statistics
* Throughput, PCI, Cell ID summaries
* Mean, Median, Min, Max, StdDev generation





3\. Anomaly Detection



* SINR sudden drop detection
* Sustained degradation (rolling window)
* PCI neighbor changes / cell reselections
* MCS downgrade detection (if logs contain MCS)





4\. Visualization



* Time-series plot for RSRP, SINR
* SINR histogram
* Automatically saved as PNGs





5\. Report Generation



Automatically generates:

* annotated\_logs.csv (all flags + rolling averages)
* kpis.json
* time\_series.png
* sinr\_hist.png
* report.html with embedded KPI summary



------------------------------------



Project Structure





rf-log-analyzer/

│

├── data/

│   ├── sample\_logs.csv

│   └── SRFG-v1.csv

│

├── src/

│   └── rf\_log\_analyzer/

│       ├── parser.py

│       ├── analyzer.py

│       ├── plotter.py

│       ├── report\_generator.py

│       ├── cli.py

│       │

│       ├── parsers/

│       │   ├── \_\_init\_\_.py

│       │   ├── base\_parser.py

│       │   └── srfg\_parser.py

│       │

│       └── \_\_init\_\_.py

│

├── tests/

│   ├── test\_parser.py

│   ├── test\_analyzer.py

│   └── test\_parsers.py

│

├── results/

│   └── (generated outputs)

│

├── README.md

└── requirements.txt



---------------------------------------



Installation



1\. Create virtual environment (Windows)

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1





2\. Install dependencies

pip install -r requirements.txt



----------------------------------------



Usage





Analyze Sample Logs

python -m src.rf\_log\_analyzer.cli --input data/sample\_logs.csv --outdir results/sample



Analyze SRFG Dataset

python -m src.rf\_log\_analyzer.cli --input data/SRFG-v1.csv --format srfg --outdir results/srfg





Open Results

start results\\sample\\report.html





--------------------------------------



Output Files Explained





File	Description



annotated\_logs.csv	Cleaned + enriched logs with flags \& moving averages

kpis.json		KPI statistics dictionary

time\_series.png		Time-series plot of RSRP \& SINR

sinr\_hist.png		Histogram of SINR distribution

report.html		HTML report combining all KPIs + plots

