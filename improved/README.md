# Are We Approaching an Economic Singularity? The two times until Singularity, computed

William D. Nordhaus, "Are We Approaching an Economic Singularity? Information Technology and the Future of Economic Growth", *American
Economic Journal: Macroeconomics* 13(1), 2021, https://doi.org/10.1257/mac.20170105.
The author published data and pasted results. The two numbers of the author's summary table (Table 7), ">100 years" twice, are typed with no program or
formula. This folder holds R and Python code that computes both from the author's files: **107 years** for the share of capital and **140 years** for the
share of information capital. The full account is in [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

## Input
The unpacked package openICPSR 111881 (https://doi.org/10.3886/E111881V1, free sign-in). Checksums are in `inputs/SOURCES.tsv`.

## Scripts
| Script | Gives |
|---|---|
| `code/read_wf1.py` | the annual series of the EViews file `shares.wf1`, read without EViews |
| `code/pasted_tables.py` | the author's pasted regression results, for the checks |
| `code/table3.R` | the regressions of Table 3 |
| `code/time_test3.R` | the year the share of capital reaches 80 percent, and the check against the author's stored forecasts |
| `code/time_test5.py` | Table 5, and the years until information capital reaches 80 percent |
| `code/earlier_run.R` | records on the author's older results, with the yearly rise as printed in 2015; nothing here enters the main numbers. One record repeats the author's pasted results and goes to `not-public/` |
| `code/compare.py` | our numbers against the printed ones in `code/printed_targets.tsv`, and the match rule |

## How to run
    sh run_all.sh <folder with the unpacked package>
    python3 test/second_route.py <folder with the unpacked package> out
    sh test/test_checks.sh <folder with the unpacked package>

The first command stops at the first script that fails, and ends with an error when a check fails. Results go to `out/`. Series, pasted results and history text taken out of the author's files go to `not-public/`, which is not part of the repository.
