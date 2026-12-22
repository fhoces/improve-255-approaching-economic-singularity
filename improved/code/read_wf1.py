#!/usr/bin/env python3
"""Read the annual series of an EViews workfile (the authors' shares.wf1) without EViews.

Usage: python3 -I read_wf1.py <shares.wf1> <folder for the data> <folder for the results>
Writes, in the data folder, shares_series.csv (one row a year, one column a series) and results_matrix.csv (the matrix
RESULTS); in the data folder also shares_history.txt (the history text EViews stored with each series, the author's text);
in the results folder, shares_series_map.csv (where each series sits in the file, first and last year with a value).

How the file is laid out (found by reading the bytes, all little-endian; not an official description):
  - it starts with the text "New MicroTSP Workfile";
  - the four bytes at 128 hold the first year, the four bytes at 140 the number of years;
  - the object table has one entry of 70 bytes an object, and the first name is at byte 314. Relative to the name:
    name-18: object type (2 bytes, 11 = series), name-16: length of the record, name-12: length of the values in bytes,
    name-8: address of the record; the four bytes at name+36 the time of the last change, in seconds since 1970; the name itself is up to 24 bytes and ends with a zero byte;
  - a series record is 22 bytes of header followed by the values as 8-byte doubles, one a year;
  - a missing value is the double 1e-37.
"""
import csv, struct, sys, os, re, time

NAME0, STEP, HEADER, SERIES = 314, 70, 22, 11

def is_na(x):
    return abs(x) < 1e-30 and x != 0

def main(path, data, out):
    os.makedirs(out, exist_ok=True); os.makedirs(data, exist_ok=True)
    b = open(path, "rb").read()
    if not b.startswith(b"New MicroTSP Workfile"):
        raise SystemExit("not an EViews workfile")
    first, = struct.unpack_from("<i", b, 128)
    n, = struct.unpack_from("<i", b, 140)
    years = list(range(first, first + n))
    series, table, hist = {}, [], []
    pos = NAME0
    while True:
        kind, = struct.unpack_from("<H", b, pos - 18)
        name = re.match(rb"[A-Z][A-Z0-9_]*(?=\x00)", b[pos:pos + 24])
        if not name:
            break
        name = name.group().decode()
        reclen, vallen, addr = struct.unpack_from("<iii", b, pos - 16)
        when = time.strftime("%Y-%m-%d", time.gmtime(struct.unpack_from("<I", b, pos + 36)[0]))
        if kind == SERIES:
            if vallen != 8 * n:
                raise SystemExit(f"{name}: {vallen} bytes of values, expected {8*n}")
            vals = struct.unpack_from(f"<{n}d", b, addr + HEADER)
            v = [None if is_na(x) else x for x in vals]
            series[name] = v
            have = [y for y, x in zip(years, v) if x is not None]
            table.append([name, "series", addr + HEADER, n, len(have), have[0] if have else "", have[-1] if have else "",
                          "no" if have and len(have) == have[-1] - have[0] + 1 else ("" if not have else "yes"), when])
        else:
            if kind == 13:   # a matrix: the values are stored column by column, 10 rows a column here
                k = vallen // 8
                m = struct.unpack_from(f"<{k}d", b, addr + reclen - vallen)
                side = int(round(k ** 0.5))
                with open(os.path.join(data, "results_matrix.csv"), "w", newline="") as f:
                    w = csv.writer(f, lineterminator="\n")
                    for r in range(side):
                        w.writerow([repr(m[c * side + r]) for c in range(side)])
            table.append([name, f"object type {kind}, not a series", addr, "", "", "", "", "", when])
        pos += STEP
    for m in re.finditer(rb"\[History\][^\x00]*", b):
        hist.append(f"byte {m.start()}: " + m.group().decode("latin-1").replace("\r", "\n").replace("\t", "\n    ").strip())
    with open(os.path.join(data, "shares_series.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["year"] + list(series))
        for i, y in enumerate(years):
            w.writerow([y] + ["NA" if series[s][i] is None else repr(series[s][i]) for s in series])
    with open(os.path.join(out, "shares_series_map.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["object", "kind", "first_byte_of_values", "years_stored", "values_present", "first_year", "last_year", "gaps", "last_changed"])
        w.writerows(table)
    open(os.path.join(data, "shares_history.txt"), "w").write("\n\n".join(hist) + "\n")
    print(f"workfile range {years[0]} to {years[-1]}; {len(series)} series read")
    for r in table: print(*r, sep="\t")

if __name__ == "__main__":
    main(*sys.argv[1:4])
