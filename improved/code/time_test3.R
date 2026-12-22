# Test 3, rising share of capital: the year the fitted share of capital reaches 80 percent.
# Use: Rscript time_test3.R <not-public folder> <out folder>
a <- commandArgs(TRUE); dat <- a[1]; out <- a[2]
d <- read.csv(file.path(dat, "shares_series.csv")); o <- read.csv(file.path(out, "table3_ours.csv"))
THRESHOLD <- 0.80   # taken as printed: the article, page 316
MAXYEAR <- 3000
path <- function(r, y) r$constant + r$trend * (y - 1929) + r$break_1990 * pmax(y - 1990, 0) + r$break_2000 * pmax(y - 2000, 0)
first80 <- function(r) { y <- (r$last_year + 1):MAXYEAR; h <- y[path(r, y) >= THRESHOLD]; if (length(h)) h[1] else NA }
last <- function(s, y) d[[s]][d$year == y]
res <- do.call(rbind, lapply(seq_len(nrow(o)), function(k) { r <- o[k, ]
  slope <- r$trend + r$break_1990 + r$break_2000; y80 <- first80(r)
  data.frame(row = r$row, series = r$series, equation = r$equation, last_data_year = r$last_year, slope_after_last_break = slope,
    share_last_year = last(r$series, r$last_year), fitted_last_year = path(r, r$last_year), year_80 = y80, years_from_last_data = y80 - r$last_year,
    years_from_2021 = y80 - 2021,
    years_from_last_observed_share = if (slope > 0) (THRESHOLD - last(r$series, r$last_year)) / slope else NA) }))
write.csv(res, file.path(out, "time_test3.csv"), row.names = FALSE)
print(res, digits = 4, row.names = FALSE)

# Same exercise with other last years of the sample (the 2015 working paper gave "plus or minus 20 years depending on the sample period").
tr <- read.csv(file.path(out, "table3_tries.csv")); tr <- tr[tr$equation == "T + DUM2000", ]
sens <- do.call(rbind, lapply(seq_len(nrow(tr)), function(k) { r <- tr[k, ]; y80 <- first80(r)
  data.frame(series = r$series, sample = paste(r$first_year, r$last_year, sep = "-"), slope_since_2000 = r$trend + r$break_2000, year_80 = y80, years_from_last_data = y80 - r$last_year) }))
write.csv(sens, file.path(out, "time_test3_samples.csv"), row.names = FALSE)
cat("\nBreak in 2000, by last year of the sample\n"); print(sens, digits = 4, row.names = FALSE)

# Not results: what other readings of the article's sentence would give (page 316: "+0.54 percent per year").
r3 <- o[o$row == "R3", ]; r6 <- o[o$row == "R6", ]
mixed <- r3; mixed$break_2000 <- r6$break_2000
lit <- function(s) (THRESHOLD - last(s, 2018)) / r6$break_2000
dg <- data.frame(reading = c("0.54 as the whole yearly rise, from the corporate share of 2018", "0.54 as the whole yearly rise, from the national share of 2018",
    "the last line of Table 3 as printed: national trend with the corporate break"),
  years_from_2018 = c(lit("KSHARE_CORP"), lit("KSHARE_NATL"), first80(mixed) - 2018))
dg$year_80 <- 2018 + ceiling(dg$years_from_2018)
write.csv(dg, file.path(out, "time_test3_other_readings.csv"), row.names = FALSE)
cat("\nOther readings, not used\n"); print(dg, digits = 4, row.names = FALSE, right = FALSE)

# Check: the forecasts stored in the authors' workfile.
cat("\nStored forecasts of the workfile against our fitted paths\n")
chk <- NULL
add <- function(name, eq, y, ours) { s <- d[[name]][match(y, d$year)]
  g <- max(abs(s - ours)); h <- y[s >= THRESHOLD]
  chk <<- rbind(chk, data.frame(stored = name, equation = eq, years = paste(range(y), collapse = "-"), largest_gap = g, equal_6_decimals = g < 5e-7,
                                stored_year_80 = if (length(h)) h[1] else NA)) }
add("KSHARE_CORF", "R6: KSHARE_CORP on trend and break 2000, 1948-2018", 1929:2200, path(r6, 1929:2200))
# The five below were saved in June 2014. KSHARE_ALL was changed in October 2016, so they cannot come out equal; the sample ending in 2013
# is the closest of four tried (older_forecasts_record.csv).
for (s in seq(1960, 2000, 10)) { x <- d[d$year >= s & d$year <= 2013, ]; m <- lm(KSHARE_ALL ~ T, x)
  add(paste0("KSHARE_ALL_", s), sprintf("KSHARE_ALL on trend, %d-%d", s, max(x$year)), s:2100, coef(m)[[1]] + coef(m)[[2]] * (s:2100 - 1929)) }
# KSHARE_PRIF: no stored series reproduces it. Its own slopes are read from the stored values and set beside the pasted 2015 run.
pr <- d[d$year %in% 1948:2150, ]; s1 <- diff(pr$KSHARE_PRIF[pr$year %in% c(1950, 1990)]) / 40; s2 <- diff(pr$KSHARE_PRIF[pr$year %in% c(2010, 2100)]) / 90
chk <- rbind(chk, data.frame(stored = "KSHARE_PRIF", equation = sprintf("not tied to a stored series; its slopes are %.9f before 2000 and a break of %.9f", s1, s2 - s1),
  years = "1948-2150", largest_gap = NA, equal_6_decimals = NA, stored_year_80 = min(pr$year[pr$KSHARE_PRIF >= THRESHOLD])))
write.csv(chk, file.path(out, "stored_forecasts_check.csv"), row.names = FALSE); print(chk, row.names = FALSE, right = FALSE)
rs <- d$RESID[match(1948:2018, d$year)] - (d$KSHARE_CORP[match(1948:2018, d$year)] - path(r6, 1948:2018))
cat(sprintf("\nStored residuals against ours for R6: largest gap %.1e\n", max(abs(rs))))
e <- d$KSHARE_CORP[match(1948:2018, d$year)] - path(r6, 1948:2018)
cat(sprintf("Root mean squared error of R6: ours %.6f, stored forecast report 0.013987\n", sqrt(mean(e^2))))
