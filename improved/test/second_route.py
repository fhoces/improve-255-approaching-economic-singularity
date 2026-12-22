#!/usr/bin/env python3
"""Second route: the same numbers with other tools. Use: python3 test/second_route.py <package folder> <out folder>
Reads the share series from the raw bytes at the addresses of shares_series_map.csv, solves each regression with numpy's least squares,
finds the 80 percent year in closed form, and takes the two dollar levels of Test 5 with pandas."""
import csv, math, os, sys, struct
import numpy as np, pandas as pd
pkg, out = sys.argv[1:3]
b = open(os.path.join(pkg, "shares.wf1"), "rb").read()
at = {r["object"]: r["first_byte_of_values"] for r in csv.DictReader(open(os.path.join(out, "shares_series_map.csv"))) if r["kind"] == "series"}
t3 = {r["row"]: r for r in csv.DictReader(open(os.path.join(out, "table3_ours.csv")))}
tt = {r["row"]: r for r in csv.DictReader(open(os.path.join(out, "time_test3.csv")))}
bad = 0
def same(what, x, y, tol=1e-8):
    global bad; ok = abs(x - y) <= tol * max(1, abs(y)); bad += not ok; print(f"  {what}: {x:.9g} and {y:.9g} {'equal' if ok else 'DIFFERENT'}")
yrs = np.arange(1948, 2019.)
for s, R in (("KSHARE_NATL", ("R1", "R2", "R3")), ("KSHARE_CORP", ("R4", "R5", "R6"))):
    v = np.frombuffer(b, "<f8", 272, int(at[s]))[19:90]
    for r, brk in zip(R, (None, 1990, 2000)):
        X = [np.ones(71), yrs] + ([np.maximum(yrs - brk, 0)] if brk else [])
        c, sse, *_ = np.linalg.lstsq(np.column_stack(X), v, rcond=None)
        same(f"{r} trend", c[1], float(t3[r]["trend"]))
        if brk:
            same(f"{r} break", c[2], float(t3[r][f"break_{brk}"]))
            year = math.ceil((0.8 - c[0] + c[2] * brk) / (c[1] + c[2])); same(f"{r} year of 80 percent", year, float(tt[r]["year_80"]))
x = pd.read_excel(os.path.join(pkg, "net-stock-capital-v5.xlsx"), sheet_name="Currcost", header=None)
y = {int(float(k)): j for j, k in enumerate(x.iloc[5]) if str(k).strip().replace('.0', '').isdigit()}
line = {str(k).strip(): i for i, k in enumerate(x[0]) if i < 110}
sh = lambda t: (float(x.iat[line["4"], y[t]]) + float(x.iat[line["76"], y[t]])) / float(x.iat[line["1"], y[t]])
t = 57 * math.log(0.8 / sh(2017)) / math.log(sh(2017) / sh(1960))
same("Test 5 years", round(t, 2), float(list(csv.DictReader(open(os.path.join(out, "time_test5.csv"))))[0]["years_from_last_data"]))
print("SECOND ROUTE " + ("FAILED" if bad else "PASSED"))
