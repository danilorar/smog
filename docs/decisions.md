# Decisions

Choices that affect our results. One section per topic, so we can both edit without clashing.

- **New choice:** copy the template at the bottom into a new section.
- **Changed your mind:** edit the section and update the date. Git keeps the old version.
- **Not agreed yet:** write "Status: open" and discuss it before building on it.

## Hourly data (step 2)
- Decision: use hourly rows, not daily averages.
- Why: the method now uses discrete Bayesian networks with hourly lags and a day/night variable, which only make sense on hourly rows.
- Source: scripts/02_clean.py
- Who / when: Danilo, 2026-12-20

## Lags (step 3)
- Why Lags: Pollution builds over hours, so past values help explain current ones. An arrow from a lag to a current value can only point forward in time, which helps the graph get directions right. 
- Kept lag 1 only (previous hour). For pollutants, lag 2 is close to a copy of lag 1 (r = 0.94-0.97).
  For WSPM (0.77) and RAIN (0.29) it is not; we drop lags 2-3 there too, to keep the network small.
- Dropped all lags of TEMP/PRES/DEWP (r > 0.98, they barely change per hour).
- Result: 21 nodes instead of 46. Source: scripts/03_pca.py

## Template (copy this, keep it last)
- Decision:
- Why:
- Source:
- Who / when:
