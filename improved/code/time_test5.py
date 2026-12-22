#!/usr/bin/env python3
"""Table 5 (share of information capital in total capital) and Test 5 (years until that share reaches 80 percent).

Use: python3 -I time_test5.py <package folder> <out folder>
Everything is computed from the typed dollar levels of BEA Table 2.1 in net-stock-capital-v5.xlsx, sheet Currcost
(year in row 6). The stored results of the authors' formulas are read only for the checks.
"""
import csv, math, os, sys, openpyxl

THRESHOLD = 0.80      # taken as printed (the article, page 317: "exceeds 80 percent of income")
pkg, out = sys.argv[1:3]
f = os.path.join(pkg, "net-stock-capital-v5.xlsx")
formulas = openpyxl.load_workbook(f)                       # typed values and formula texts
cached = openpyxl.load_workbook(f, data_only=True)         # stored results of the formulas
C, K = formulas["Currcost"], cached["Currcost"]
col = {int(C.cell(6, c).value): c for c in range(3, C.max_column + 1) if str(C.cell(6, c).value).strip().isdigit()}
TOTAL = 8                                                  # BEA line 1, private fixed assets

def level(row, year):
    v = C.cell(row, col[year]).value
    if not isinstance(v, (int, float)):
        raise SystemExit(f"row {row}, {year}: not a typed number ({v!r})")
    return v

# name, BEA row in the sheet, the authors' share row, the row of Table 5 (sheet table, columns G to I)
LINES = [("Equipment", 9, 135, 36), ("Nonresidential equipment", 10, 136, 37), ("Information processing equipment", 11, 137, 38),
         ("Computers and peripheral equipment", 12, 138, 39), ("Intellectual property products", 83, 139, 40),
         ("Nonresidential intellectual property products", 84, 140, 41), ("Software", 85, 141, 42), ("Research and development", 89, 142, 43)]
fails, n = 0, 0
with open(os.path.join(out, "table5_ours.csv"), "w", newline="") as g:
    w = csv.writer(g, lineterminator="\n"); w.writerow(["sector", "1960", "1990", "2017"])
    for name, r, rs, rt in LINES:
        ours = {y: level(r, y) / level(TOTAL, y) for y in col}
        for y in col:                                      # every year of the authors' share rows
            n += 1; fails += abs(ours[y] - K.cell(rs, col[y]).value) > 1e-12
        for y, c in ((1960, 7), (1990, 8), (2017, 9)):     # Table 5 itself
            n += 1; fails += abs(ours[y] - cached["table"].cell(rt, c).value) > 1e-12
        w.writerow([name] + [f"{ours[y]:.9f}" for y in (1960, 1990, 2017)])
info = {y: (level(11, y) + level(83, y)) / level(TOTAL, y) for y in col}      # the authors' row 144, "Total IP capital"
for y in col:
    n += 1; fails += abs(info[y] - K.cell(144, col[y]).value) > 1e-12
print(f"Shares of rows 135 to 142 and 144 and Table 5: {n} values compared with the authors' stored results, {fails} different.",
      "TABLE 5 CHECK PASSED" if not fails else "TABLE 5 CHECK FAILED")

def years(s0, s1, span):
    """Years from the last date until the share reaches the threshold at the average growth rate of the period."""
    rate = math.log(s1 / s0) / span
    return rate, (math.log(THRESHOLD / s1) / rate if rate > 0 else None)

equip = {y: level(11, y) / level(TOTAL, y) for y in col}; ipp = {y: level(83, y) / level(TOTAL, y) for y in col}
S1 = [formulas["Sheet1"].cell(r, 6).value for r in range(1, 54)]
cases = [("main", "information processing equipment plus intellectual property products (the authors' row 144)", "1960-2017", info[1960], info[2017], 57, 2017),
         ("other share", "typed column F of sheet Sheet1, 53 values with no label, read as 1960 to 2012", "1960-2012", S1[0], S1[-1], 52, 2012),
         ("other share", "intellectual property products alone", "1960-2017", ipp[1960], ipp[2017], 57, 2017),
         ("other share", "information processing equipment alone", "1960-2017", equip[1960], equip[2017], 57, 2017),
         ("other period", "as main", "1960-2012", info[1960], info[2012], 52, 2012),
         ("other period", "as main", "1990-2017", info[1990], info[2017], 27, 2017),
         ("other period", "as main", "1960-1990 rate, from 2017", None, None, None, 2017)]
with open(os.path.join(out, "time_test5.csv"), "w", newline="") as g:
    w = csv.writer(g, lineterminator="\n")
    w.writerow(["case", "share", "period", "share_first", "share_last", "growth_percent_a_year", "years_from_last_data", "year_80"])
    for kind, what, per, a, b, span, last in cases:
        if a is None:
            rate = math.log(info[1990] / info[1960]) / 30; a, b = info[1960], info[2017]; t = math.log(THRESHOLD / b) / rate
        else:
            rate, t = years(a, b, span)
        w.writerow([kind, what, per, f"{a:.9f}", f"{b:.9f}", f"{100*rate:.4f}", f"{t:.2f}", f"{last + math.ceil(t)}"])
        print(f"  {kind:12s} {per:26s} {100*rate:6.3f} percent a year, {t:6.1f} years, {last + math.ceil(t)}   {what}")
gap = max(abs(S1[y - 1960] / info[y] - 1) for y in range(1960, 2013))
print(f"Sheet1 column F against row 144, 1960 to 2012: largest relative gap {gap:.3f} (the column looks like an earlier issue of the same series)")
