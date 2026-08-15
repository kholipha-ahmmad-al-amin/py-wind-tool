"""Py Wind Tool

A functional Python analysis project for py wind tool using deterministic sample data and a generated report.

Owner: Kholipha Ahmmad Al-Amin
"""
import csv,json
from pathlib import Path
from statistics import mean
DATA=Path(__file__).resolve().parents[1]/"data"/"sample.csv"
def analyze(path=DATA):
    with open(path,encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
    values=[float(r["value"]) for r in rows]
    return {"rows":len(rows),"total":round(sum(values),2),"average":round(mean(values),2),"minimum":min(values),"maximum":max(values),"above_average":sum(v>=mean(values) for v in values)}
if __name__=="__main__": print(json.dumps(analyze(),indent=2))
