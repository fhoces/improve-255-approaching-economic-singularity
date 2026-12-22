# Improvement report: Are We Approaching an Economic Singularity?

| | |
|---|---|
| Study | Are We Approaching an Economic Singularity? Information Technology and the Future of Economic Growth |
| Authors | William D. Nordhaus, 2021 |
| Version used | American Economic Journal: Macroeconomics 13(1), January 2021, pages 299-332, https://doi.org/10.1257/mac.20170105, read in the journal PDF on the author's own site (https://williamdnordhaus.com/files/williamdnordhaus/files/singularity-2021.pdf) |
| Census score before | 4 of 7: licensed software, needs EViews |
| Census score after | 6 of 7: our code, run on the author's processed data, agrees with the main output under a match rule proposed by the census project; marks "our code", "data processed by the author", "80 percent threshold taken as printed", "verdict words taken as typed" |
| Date | 22 December 2026 |
| Done by | Fable 5.2 (plan, 21 November 2026) and two agents on Claude Opus 5.6 (the first: code, checks and report; the second: the check of the work and corrections), under the census project's improvement protocol |
| Cost | 4.15 dollars at API list prices: 2.87 for the code and its checks and 1.28 for the second check, both of 22 December |

## 1. Summary
The author published the data and pasted results, but the two times until Singularity in the author's summary table are typed text with no
program or formula behind them. This work adds code that computes both from the author's files: 107 years for the share of capital and about
140 years for the share of information capital, against ">100 years" printed for each. The new score means that anyone can now
recompute the two numbers with free software, starting from the author's processed data.

## 2. What the authors published
The replication package openICPSR 111881 (https://doi.org/10.3886/E111881V1), 15 files: spreadsheets, two EViews files with data, one
EViews program and a readme. The program makes Table 1 only. Table 3 is pasted output, and Table 7 is typed.

Searched on 22 December 2026, by script:

| Place | Result |
|---|---|
| AEA page of the article | links the package and the author's disclosure; no separate appendix |
| Author's disclosure statement | one page, no data or code |
| The author's site, williamdnordhaus.com | the article as a PDF; no data or code for it. Both pages of the publication list were read. The shared folder linked on every page (yale.app.box.com) was listed: its five folders hold climate-model files, one climate appendix, one comment on discounting and a publication list |
| Yale economics department pages | the article is listed, with a link to the AEA |
| OSF, DataCite | nothing beyond the package |
| GitHub, search of repository names and descriptions | no result for two searches |
| Zenodo | no record of this study among the first 20 of 236 results |
| Harvard Dataverse | its own search answered with an error (504) five times. Its deposits are listed at DataCite: two by the author, both on other subjects |

## 3. What was improved
**A reader for the EViews file** (`code/read_wf1.py`). It takes the 16 annual series out of `shares.wf1` without EViews.

**The regressions of Table 3** (`code/table3.R`). The share of capital is regressed on time, alone and with a break in 1990 or in
2000, for the overall economy and for corporations, 1948 to 2018.

**The time for Test 3** (`code/time_test3.R`). It extends each fitted line to the year when the share of capital reaches 80 percent.

**Table 5 and the time for Test 5** (`code/time_test5.py`). It computes the shares of information capital from the dollar amounts in
the author's copy of a Bureau of Economic Analysis (BEA) table. It then extends their total to 80 percent at its average growth.

**The comparison** (`code/compare.py`). It sets the results beside the printed ones and applies the match rule.

## 4. How it was checked
One agent wrote the code and ran the checks. A second agent ran everything again from a freshly unpacked package, got identical result files,
and read the code against the article. It corrected one error: the script that runs everything ended without an error when one of its steps
stopped or the match failed. No number moved. The regressions and the times were saved before the
article itself was opened, and their files have not changed since. Added after it: the comparison with print, a table of other readings, and the
choice of the corporate regression as the main line of Test 3 (both lines were already computed).

- **Main result: agrees.** Under the proposed rule all three conditions hold.

| Table 7, page 321 | Published | This work | Year |
|---|---|---|---|
| **Test 3**, rising share of capital (corporations, the regression the text points to) | **>100 years** | **107 years** | 2125 |
| Test 3, the same for the overall economy | | 115 years | 2133 |
| **Test 5**, rising share of information capital | **>100 years** | **140 years** | 2157 |

- **Condition (a), Table 3 (page 316): passed.** All 10 printed coefficients are equal at the printed digits, and 9 of the 10
  t-statistics. The tenth is printed as 1.97 and is -1.97 in the author's file, so a minus sign was lost in print. Our six regressions
  equal the author's pasted output to about 13 digits.
- **Condition (b), the author's own forecast: passed.** One stored series in the author's file continues the corporate regression to 2200. Ours equals
  it in each of the 272 years.
- **Condition (c), both times over 100 years: passed.** See the table.
- **Table 5 (page 318): 24 of 24 numbers equal.** The shares also equal the author's stored results in every year from 1925 to 2017.
- **Five older forecasts in the file are close, not equal.** They date from June 2014, and the series behind them was changed in October
  2016. The largest gap up to 2100 is 0.0003.
- **One older forecast, KSHARE_PRIF, could not be tied to a series in the file.** Its slopes equal the 2015 version of Table 3. It reaches 80 percent in 2101, and the
  2015 working paper prints 2100 (page 23).
- **A second route agrees.** Other code, with other tools, gives the same coefficients and dates. It takes from the first reader only the place of each series in the file.
- **The checks can fail.** A changed coefficient, a sample one year shorter and a time of 99.5 years are each rejected. A step that stops ends the whole run with an error.
- **A run in a separate copy**, from a freshly unpacked package, gave identical result files. The package's files were not changed.

**Points in the published work, recorded and not corrected**
- **Table 3 mixes the two sectors.** The trends sit under the right sector, but the breaks are crossed: those printed under "Non-farm
  business" (0.36 and 0.45) come from the overall economy, and those under "Overall economy" (0.38 and 0.54) come from the other sector. The
  crossing is in the cell formulas of `regression-shares.xlsx`.
- **"Trend since 1990" and "Trend since 2000" in Table 3 are changes in trend, not trends.** The 2015 working paper printed the trend plus the break
  under the same headings (0.21, 0.42, 0.19 and 0.47, page 23). The article prints the break alone. The rise since 1990 is 0.21 percentage points a year for
  the overall economy and 0.23 for corporations, against "about 0.4" on page 315. Since 2000 it is 0.35 and 0.43, against "0.5".
- **The sector called "Non-farm business" is the corporate sector.** The author's file and the legend of Figure 5 (page 315) say corporate.
- **In the 2015 working paper the two sector names look swapped.** Its "Non-farm business" lines nearly equal our regressions for the entire economy.

## 5. What it does not do
- It does not show that the bound is robust. **The 107 years rest on data up to 2018.** With the same regression ending in any year from 2012 to
  2017, the corporate share gives 82 to 97 years. The overall economy gives 90 to 100 with samples ending in 2012 to 2016 (`out/time_test3_samples.csv`).
- It does not settle what the article's text meant by its rate. Page 316 speaks of "+0.54 percent per year". That is only the change in trend. The rise since 2000 in
  the regression is 0.43 a year. Taken as the whole rise, 0.54 would give 79 to 91 years, less than the printed bound. The same sentence in 2015 gave the whole rise, 0.47.
- It does not start from the raw BEA tables. The shares of capital arrive already built, and nothing in the package says how.
- It does not rebuild the simulation behind the 80 percent threshold.
- It does not judge the six tests. The words Positive, Negative and Ambiguous are the author's.
- It does not redo Tables 1, 2, 4 and 6 or the appendix.

## 6. Choices the paper does not state
All eleven are in `out/choices.tsv`. The ones that matter most:

- **The match rule and the main result** (C2, C3), proposed by the census project, not set by the author. The author prints a bound, so closeness in percent has no meaning.
- **Which regression gives the date of Test 3** (C6). The text says "the last set of estimates in Table 3 (+0.54 percent per year)". The
  0.54 belongs to the corporate regression. The overall economy is shown beside it.
- **The yearly rise** (C7) is the trend plus the break, as in the author's stored forecast and in the 2015 working paper (`out/rate_in_2015_record.csv`).
- **The start of the count** (C8) is the last year of data. From 2021 the times are 104 and 136 years.
- **The share projected in Test 5** (C10) is information processing equipment plus intellectual property products, the row "Total IP capital" of the author's
  workbook. Three other shares give 136 to 280 years.
- **The period of its growth** (C11) is 1960 to 2017. The text says 1960-2018, but the workbook ends in 2017. With the growth of 1990 to 2017 the time
  is 472 years. With that of 1960 to 1990 it is 85.

## 7. How to get the data
The package is at openICPSR, https://doi.org/10.3886/E111881V1. The download needs a free sign-in. The article is open on the author's site. Checksums are in
`inputs/SOURCES.tsv`. This repository holds none of these files, nor the series taken out of them.

## 8. How to run it
R (run with 4.4.0, no added packages) and Python 3 with openpyxl (run with Python 3.11.11 and openpyxl 3.1.5). The second route also needs numpy (1.26.4)
and pandas (2.2.3). EViews is not needed.

From the folder `improved/`:

```
sh run_all.sh <folder with the unpacked package>
python3 test/second_route.py <folder with the unpacked package> out
sh test/test_checks.sh <folder with the unpacked package>
```

## 9. Files
- improved/ (the files of this work): `README.md`; `run_all.sh`; `code/`, the scripts and the printed numbers; `out/`, the choices, the results and the
  comparisons; `test/`, the second route and the test of the checks; `inputs/SOURCES.tsv`, the list of files to download. The run also makes a folder `not-public/` (series and pasted results taken from the author's files, and the
  records that repeat them), which is not part of the repository.
