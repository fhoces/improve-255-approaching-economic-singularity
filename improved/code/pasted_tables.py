#!/usr/bin/env python3
"""Copy the pasted Table 3 results out of the authors' regression-shares.xlsx into a csv our R script can compare with.
Use: python3 -I pasted_tables.py <package folder> <not-public folder>"""
import csv, os, sys, openpyxl
pkg, dat = sys.argv[1:3]
cols = ["trend", "t_trend", "break_1990", "t_break_1990", "break_2000", "t_break_2000", "r_squared"]
ws = openpyxl.load_workbook(os.path.join(pkg, "regression-shares.xlsx"), data_only=True)["table3"]
with open(os.path.join(dat, "table3_pasted.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["row"] + cols)
    for r in range(5, 11):                       # cells B5:I10, the run "Last updated: 08/07/19"
        w.writerow([ws.cell(r, 2).value] + [repr(ws.cell(r, c).value) for c in range(3, 10)])
with open(os.path.join(dat, "table3_pasted_2015.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["row", "trend", "t_trend", "break_later", "t_break_later"])
    for r in range(11, 17):                      # cells H11:L16, the earlier run (printed in the 2015 working paper)
        w.writerow([ws.cell(r, 8).value] + [repr(ws.cell(r, c).value) for c in range(9, 13)])
