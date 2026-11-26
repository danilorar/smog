# Decision log

One line per choice that affects results. Newest at the bottom.

| Date | Decision | Why | Who |
| --- | --- | --- | --- |
| 2026-11-26 | Cluster once before training; clusters fixed during federated rounds (option 1) | simpler and easier to defend; reclustering kept as optional extra | Danilo |
| 2026-11-26 | Start with Beijing data; synthetic data added last through the same pipeline | get familiar with real data first; method code stays data-agnostic | Danilo |
| 2026-11-26 | 11 graph variables: PM2.5, PM10, SO2, NO2, CO, O3, TEMP, PRES, DEWP, RAIN, WSPM | numeric variables only; wind direction is categorical | Danilo |
| 2026-11-27 | Daily averages instead of hourly: rows closer to independent and no time-of-day effects | hourly rows are strongly autocorrelated (NOTEARS assumes independence); daily cycles (temperature, O3, traffic) are averaged away; ~1,400 rows per station is enough for 11 variables | Danilo |
| 2026-11-27 | Rows with any missing value dropped; each station standardized independently (z-score) | NOTEARS has no missing-value handling; per-station standardization removes location/season offsets so graphs are comparable across stations | Danilo |
| 2026-11-27 | Keep all days regardless of how many complete hours they contain | 5–13% of hourly rows dropped per station; remaining days range 1,320–1,451 per station (out of 1,461 max); no station loses more than 10% of days. Optional improvement: drop days with fewer than 18 complete hours to reduce noise — not done now | Danilo |
