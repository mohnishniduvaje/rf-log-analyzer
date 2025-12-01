import os
from jinja2 import Template
import json

HTML_TEMPLATE = """
<html><head><title>RF Log Analyzer Report</title></head><body>
<h1>RF Log Analyzer Report</h1>
<h2>KPIs</h2>
<pre>{{ kpis }}</pre>
<h2>Plots</h2>
<ul>
{% for p in plots %}
  <li><img src="{{ p }}" width="800"></li>
{% endfor %}
</ul>
</body></html>
"""

def write_json(kpis, path='results/kpis.json'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,'w') as f:
        json.dump(kpis, f, indent=2)

def write_html_report(kpis, plots: list, path='results/report.html'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # If report lives in results/, make image paths relative to the report file.
    report_dir = os.path.dirname(path) or '.'
    adjusted = []
    for p in plots:
        # if absolute or already inside report_dir, use basename; else use provided path
        if os.path.commonpath([os.path.abspath(p), os.path.abspath(report_dir)]) == os.path.abspath(report_dir):
            adjusted.append(os.path.basename(p))
        else:
            adjusted.append(p)
    tpl = Template(HTML_TEMPLATE)
    html = tpl.render(kpis=json.dumps(kpis, indent=2), plots=adjusted)
    with open(path,'w', encoding='utf-8') as f:
        f.write(html)
    return path