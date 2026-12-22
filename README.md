# Improvement of "Are We Approaching an Economic Singularity? Information Technology and the Future of Economic Growth" (Nordhaus)

*American Economic Journal: Macroeconomics* 13(1), January 2021, pages 299-332, https://doi.org/10.1257/mac.20170105.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: R and Python code that computes the two
times until Singularity of the summary table (Table 7), printed as ">100 years" each, from the author's processed data. The code gives 107 years
for the share of capital (corporate sector) and 140 years for the share of information capital. The corporate result is under 100 years when the
sample ends in 2012 to 2017 (82 to 97 years). Everything is in `improved/`. The repository holds none of the author's materials: no paper, no data
file, no series and no pasted table. The run makes them from the package you download.

## Where to get the original materials

- **The paper**: https://williamdnordhaus.com/files/williamdnordhaus/files/singularity-2021.pdf (open), or the journal at
  https://doi.org/10.1257/mac.20170105. The 2015 working paper (NBER Working Paper 21547, https://www.nber.org/papers/w21547) is used for four printed rates.
- **The author's files**: the replication package openICPSR 111881, https://doi.org/10.3886/E111881V1 (public, behind a free sign-in; 15 files). The run needs
  `shares.wf1`, `regression-shares.xlsx`, `net-stock-capital-v5.xlsx` and `summary-test-table.xlsx`. Unpack the package into one folder.
  Checksums are in `improved/inputs/SOURCES.tsv`.
- Nothing else is used. The Bureau of Economic Analysis tables and the capital shares arrive inside the package already built.

## Running

R (4.4.0, no added packages) and Python 3 with openpyxl. The second route also needs numpy and pandas. EViews is not needed.
From `improved/`, with `PKG` the folder holding the unpacked package:

    sh run_all.sh PKG                          # the regressions, the two times, the comparison and the match rule
    python3 test/second_route.py PKG out       # the same numbers with other tools
    sh test/test_checks.sh PKG                 # the checks must fail on spoiled inputs

The run makes a folder `improved/not-public/` with series and pasted results taken from the author's files. Do not publish it.
