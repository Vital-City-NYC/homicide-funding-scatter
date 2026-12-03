#!/usr/bin/env python3
"""Write chart-data.json from data.csv.

chart-data.json gives the "See the data" and "Download the data" buttons under this
chart on vitalcitynyc.org (vc-chart-tools) the numbers behind it. Rerun after any
change to data.csv.
"""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.reader(open(ROOT / "data.csv", newline="")))
assert rows[0] == ["city", "state", "funding_vs_similar_pct",
                   "homicide_rate_change_2019_2021", "homicide_rate_change_2021_2024"], rows[0]
head = ["City", "State", "Recovery funding vs. similar cities (%)",
        "Change in homicide rate per 100,000, 2019–2021",
        "Change in homicide rate per 100,000, 2021–2024"]
out = {"charts": [{
    "title": "Homicide fell most where it had risen most, not where federal recovery funding was highest",
    "decimals": 1,
    "tables": [{"name": f"{len(rows) - 1} cities", "rows": [head] + rows[1:]}],
    "sources": [
        {"name": "Analysis by Ethan Doshi (working paper)",
         "url": "https://www.crimrxiv.com/pub/bmqcnp64/release/5"},
        {"name": "U.S. Treasury State and Local Fiscal Recovery Funds reports",
         "url": "https://home.treasury.gov/policy-issues/coronavirus/assistance-for-state-local-and-tribal-governments/state-and-local-fiscal-recovery-funds/public-data"},
        {"name": "FBI Uniform Crime Reporting data compiled by Jacob Kaplan",
         "url": "https://www.openicpsr.org/openicpsr/project/100707"},
    ]}]}
(ROOT / "chart-data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(f"wrote chart-data.json ({len(rows) - 1} cities)")
