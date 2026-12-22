# Table 3: the capital share on a time trend, with breaks in 1990 and 2000.
# Use: Rscript table3.R <not-public folder> <out folder> <pasted results csv>
# Base R only. Each regression is ordinary least squares with a constant, as in the authors' pasted output.
a <- commandArgs(TRUE); dat <- a[1]; out <- a[2]; pasted <- read.csv(a[3])
d <- read.csv(file.path(dat, "shares_series.csv"))

# The dummies as the workfile's history builds them: 0 up to the break year, then rising by 1 a year.
d$b1990 <- pmax(d$year - 1990, 0); d$b2000 <- pmax(d$year - 2000, 0)
stopifnot(all(d$b1990 == d$DUM1990), all(d$b2000 == d$DUM2000), all(d$T == d$year - 1929))

fit <- function(y, from, to, rhs) {
  s <- d[d$year >= from & d$year <= to & !is.na(d[[y]]), ]
  m <- lm(as.formula(paste(y, "~", rhs)), s); z <- summary(m)
  g <- function(v, k) if (v %in% rownames(z$coefficients)) z$coefficients[v, k] else 0
  data.frame(series = y, first_year = min(s$year), last_year = max(s$year), equation = rhs, n = nrow(s),
    constant = coef(m)[[1]], trend = g("T", 1), t_trend = g("T", 3), break_1990 = g("DUM1990", 1), t_break_1990 = g("DUM1990", 3),
    break_2000 = g("DUM2000", 1), t_break_2000 = g("DUM2000", 3), r_squared = z$r.squared)
}
eqs <- c("T", "T + DUM1990", "T + DUM2000")

# Every try: five share series, start 1948, each last year the workfile's names and samples point to.
tries <- NULL
for (y in c("KSHARE_NATL", "KSHARE_CORP", "KSHARE_ALL", "KSHARE_PRIVNFBUS", "KSHARE_PRIVBUS"))
  for (end in 2012:2018) if (max(d$year[!is.na(d[[y]])]) >= end)
    for (e in eqs) tries <- rbind(tries, fit(y, 1948, end, e))
cols <- c("trend", "t_trend", "break_1990", "t_break_1990", "break_2000", "t_break_2000", "r_squared")

# Which block of pasted results does each try equal? Largest relative gap over the seven pasted numbers.
gap <- function(x, p) max(ifelse(p == 0, abs(x), abs(x / p - 1)))
for (k in seq_len(nrow(tries))) {
  g <- apply(pasted[, cols], 1, function(p) gap(unlist(tries[k, cols]), p))
  tries$closest_pasted_row[k] <- pasted$row[which.min(g)]; tries$largest_relative_gap[k] <- min(g)
}
write.csv(tries, file.path(out, "table3_tries.csv"), row.names = FALSE)

# The block the pasted results belong to: chosen by the match of all three rows of a block, reported above.
ours <- rbind(cbind(row = c("R1", "R2", "R3"), do.call(rbind, lapply(eqs, function(e) fit("KSHARE_NATL", 1948, 2018, e)))),
              cbind(row = c("R4", "R5", "R6"), do.call(rbind, lapply(eqs, function(e) fit("KSHARE_CORP", 1948, 2018, e)))))
write.csv(ours, file.path(out, "table3_ours.csv"), row.names = FALSE)
cat("Table 3, later run: our numbers against the pasted ones (coefficient, t and R-squared, all digits)\n")
bad <- 0
for (k in 1:6) { p <- pasted[pasted$row == ours$row[k], cols]; g <- gap(unlist(ours[k, cols]), unlist(p)); bad <- bad + (g > 1e-9)
  cat(sprintf("  %s %-12s %-12s trend %.9f  break 1990 %.9f  break 2000 %.9f  largest relative gap %.1e  %s\n", ours$row[k], ours$series[k],
              ours$equation[k], ours$trend[k], ours$break_1990[k], ours$break_2000[k], g, ifelse(g <= 1e-9, "equal", "DIFFERENT"))) }
cat(if (bad) "TABLE 3 CHECK FAILED\n" else "TABLE 3 CHECK PASSED\n")
