# Records on the authors' files that change nothing in the results: the earlier (2015) run of Table 3 and the older stored forecasts.
# Use: Rscript earlier_run.R <not-public folder> <out folder>
# earlier_run_record.csv repeats the author's pasted results, so it goes to the not-public folder, not to out/.
a <- commandArgs(TRUE); dat <- a[1]; out <- a[2]
d <- read.csv(file.path(dat, "shares_series.csv")); p <- read.csv(file.path(dat, "table3_pasted_2015.csv")); tr <- read.csv(file.path(out, "table3_tries.csv"))
sl <- c("trend", "break_1990", "break_2000")
cat("Earlier run pasted in the workbook (cells H11:L16) against our regressions on the series the workfile holds today, sample 1948-2013\n")
eq <- rep(c("T", "T + DUM1990", "T + DUM2000"), 2)
r <- NULL
for (s in c("KSHARE_ALL", "KSHARE_PRIVNFBUS")) for (k in 1:6) {
  o <- tr[tr$series == s & tr$last_year == 2013 & tr$equation == eq[k], ]
  r <- rbind(r, data.frame(pasted_row = p$row[k], printed_2015_as = ifelse(k <= 3, "Non-farm business", "Overall economy"), compared_with = s,
    pasted_trend = p$trend[k], our_trend = o$trend, pasted_t = p$t_trend[k], our_t = o$t_trend, pasted_break = p$break_later[k], our_break = o$break_1990 + o$break_2000))
}
write.csv(r, file.path(dat, "earlier_run_record.csv"), row.names = FALSE); print(r, digits = 5, row.names = FALSE)
cat("\nOlder stored forecasts KSHARE_ALL_1960 to _2000 (saved in June 2014, before KSHARE_ALL was last changed in October 2016)\n")
q <- NULL
for (s in seq(1960, 2000, 10)) for (e in 2012:2015) { x <- d[d$year >= s & d$year <= e, ]; m <- lm(KSHARE_ALL ~ T, x); y <- s:2100
  st <- d[[paste0("KSHARE_ALL_", s)]][match(y, d$year)]
  q <- rbind(q, data.frame(stored = paste0("KSHARE_ALL_", s), our_sample = paste(s, e, sep = "-"), stored_slope = (st[length(st)] - st[1]) / (length(st) - 1),
                           our_slope = coef(m)[[2]], largest_gap_to_2100 = max(abs(st - coef(m)[[1]] - coef(m)[[2]] * (y - 1929))))) }
write.csv(q, file.path(out, "older_forecasts_record.csv"), row.names = FALSE); print(q, digits = 4, row.names = FALSE)

# What the printed yearly rise meant in 2015. The working paper (NBER 21547, page 23) prints 0.21, 0.42, 0.19 and 0.47 percent as the trend since the
# break, and says 80 percent is reached in "2100 (plus or minus 20 years ...)". These are trend plus break. The article prints the break alone.
k <- c(2, 3, 5, 6); f <- d[!is.na(d$KSHARE_PRIF), ]
z <- data.frame(pasted_row = p$row[k], break_alone_percent = 100 * p$break_later[k], trend_plus_break_percent = 100 * (p$trend + p$break_later)[k],
                printed_2015_percent = c("0.21", "0.42", "0.19", "0.47"))
z$printed_is_trend_plus_break <- sprintf("%.2f", z$trend_plus_break_percent) == z$printed_2015_percent
z$stored_forecast_reaches_80 <- c(NA, NA, NA, min(f$year[f$KSHARE_PRIF >= 0.80]))
write.csv(z, file.path(out, "rate_in_2015_record.csv"), row.names = FALSE)
cat("\nThe yearly rise printed in 2015\n"); print(z, digits = 4, row.names = FALSE)
