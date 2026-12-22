#!/usr/bin/env python3
"""Set our two times beside the authors' summary table and apply the match rule. Use: python3 -I compare.py <package folder> <out folder>
Writes table7_ours.csv, printed_comparison.csv (Tables 3 and 5 of the article) and match.txt."""
import csv, os, re, sys, openpyxl
pkg, out = sys.argv[1:3]
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(out, n))))

def line_of(script, text):
    for i, l in enumerate(open(os.path.join(here, script)), 1):
        if text in l: return f"code/{script} line {i}"
    raise SystemExit(f"{text} not found in {script}")

def bound(text):
    """'> 100 years' -> 100.0; anything else is not a bound"""
    m = re.fullmatch(r">\s*(\d+(?:\.\d+)?)\s*years", str(text).strip()); return float(m.group(1)) if m else None

t3 = {r["row"]: r for r in rd("time_test3.csv")}
t5 = rd("time_test5.csv")[0]; assert t5["case"] == "main"
src3, src5 = line_of("time_test3.R", "first80 <- function"), line_of("time_test5.py", "def years(")
ws = openpyxl.load_workbook(os.path.join(pkg, "summary-test-table.xlsx"), data_only=True)["table"]
rows, ok = [], []
for r in range(4, 10):
    test, verdict, printed = (ws.cell(r, c).value for c in (3, 4, 5))
    add = lambda what, y, year, src, inp: rows.append([test, verdict, "author's judgment, not computed", printed, what, y, year, src, inp])
    if test.startswith("Test 3"):
        for k, name in (("R6", "corporate sector (main: the regression with +0.54 percent)"), ("R3", "overall economy")):
            y = float(t3[k]["years_from_last_data"]); add(f"capital share, {name}, break in trend in 2000, sample 1948-2018", f"{y:.0f}", t3[k]["year_80"], src3, "shares.wf1")
            ok.append((test[:6] + ", " + name, printed, y))
    elif test.startswith("Test 5"):
        y = float(t5["years_from_last_data"]); add(f"{t5['share']}, average growth {t5['period']}", f"{y:.0f}", t5["year_80"], src5, "net-stock-capital-v5.xlsx, sheet Currcost")
        ok.append((test[:6], printed, y))
    else: add("", "", "", "", "")
with open(os.path.join(out, "table7_ours.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["test", "verdict_word_as_typed_by_the_author", "note", "time_until_singularity_as_typed", "our_calculation", "our_years_from_last_data", "our_year", "code", "input"])
    w.writerows(rows)
L = []
gaps = [r for r in rd("table3_tries.csv") if r["last_year"] == "2018"]
a = len(gaps) == 6 and all(float(r["largest_relative_gap"]) < 1e-9 for r in gaps)
L.append(f"(a) Table 3: our coefficients equal the authors' pasted results, all digits: {'yes' if a else 'NO'}")
key = {"table3_ours.csv": "row", "table5_ours.csv": "sector"}; ours = {f: {r[k]: r for r in rd(f)} for f, k in key.items()}
P, coef = [], True
for r in csv.DictReader(open(os.path.join(here, "printed_targets.tsv")), delimiter="\t"):
    o = ours[r["our_file"]][r["our_row"]]; x = float(o[r["our_column"]]) * (100 if "percent" in r["place"] else 1)
    same = f"{x:.{int(r['decimals'])}f}" == r["printed"]; flip = not same and f"{abs(x):.{int(r['decimals'])}f}" == r["printed"].lstrip("-")
    if r["table"].startswith("Table 3") and "percent" in r["place"]: coef &= same
    P.append([r["table"], r["place"], r["printed"], f"{x:.6f}", r["our_row"], o.get("series", ""), "equal" if same else "equal but for the sign" if flip else "DIFFERENT"])
with open(os.path.join(out, "printed_comparison.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["table", "place_in_the_article", "printed", "ours", "our_row", "our_series", "result"]); w.writerows(P)
for t in ("Table 3", "Table 5"):
    q = [r for r in P if r[0].startswith(t)]
    L.append(f"(a) {t} of the article: {sum(r[6] == 'equal' for r in q)} of {len(q)} printed numbers equal at the printed digits" + "".join(f"; {r[1]}: printed {r[2]}, ours {r[3]}, {r[6]}" for r in q if r[6] != "equal"))
a = a and coef
c = [r for r in rd("stored_forecasts_check.csv") if r["stored"] == "KSHARE_CORF"][0]
b = c["equal_6_decimals"] == "TRUE"
L.append(f"(b) Fitted path equals the authors' stored forecast of August 2019, {c['years']}, to 6 decimals: {'yes' if b else 'NO'} (largest gap {float(c['largest_gap']):.1e})")
good = True
for name, printed, y in ok:
    p = bound(printed); g = p is not None and y > p; good &= g
    L.append(f"(c) {name}: typed {printed!r}, ours {y:.1f} years: {'inside the bound' if g else 'OUTSIDE THE BOUND'}")
L.append("RESULT: " + ("all three conditions of the proposed match rule hold" if a and b and good else "NOT ALL CONDITIONS HOLD"))
open(os.path.join(out, "match.txt"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
