# Handoff log

Read this at the start of every session. Add a new entry at the TOP when you stop.
Template:

```
## YYYY-MM-DD, <name> (<human or agent>)
Done:
-
Next:
-
Open problems / questions for teammate:
-
```
## 2026-12-24, Sebastian (Using bnlearn to learn causal structure)
I fixed the preprocessing and started using bnleanr to find the causal structure. I choose PM2.5 as the feature we want to predict.

Done:
- Copied the strategy used by Feirera, the only thing left is to implement a bootstrap method.

Open problems / questions for teammate:
- Do we use wind direction it is already discretized but we might want to lower the amount of possible states
- From your data analysis you found that Rain occurence is not that useful, do we remove it or use it as the feature we want to predict?.
- The algorithm is quite slow and it takes quite som time to run one iteration. If we were to bootstrap for hundreds of iterations as done in Feirera it would take time, it also seems like the bnlearn implementation is deterministic (I'll look into it).
   
## 2026-12-21, Sebastian (no Push acess, Started working on k-means and preprocessing)
I have mostly focused on reproducing the Fereiras paper

Done:
- Discretized all features for hours i used morning, afternoon and night, I used 3 centroids for k-means (same as Feirera)
Next: 
- Clean up the code
- Divide the data set into training and testing, this should be done even before doing k-means
- possibly do a chi-square test of independece to see if station id is a needed feature, but for that we need to decide what feature we are aiming to predict.
Open problems / questions for teammate: 
- Do we use wind direction, it is already discretized and it might turn out to be useful, no pca has been done on this feature. 

## 2026-12-21, Danilo (new plan, data ready, PCA done)
The plan changed: discrete Bayesian networks per station instead of NOTEARS. Read CLAUDE.md first;
the November entries below describe the old plan.

Done:
- 01_downloads.py + 02_clean.py: hourly data, rows with missing values dropped, lags, season and day/night added.
- Split in time: train Mar 2013 - Feb 2016, test Mar 2016 - Feb 2017, 12 stations each.
- data.ipynb: histograms of the 11 variables. RAIN is 0 in 96% of the training hours.
- 03_pca.py: PCA and correlations. Led to keeping lag 1 only, 21 nodes (see decisions.md).
Next:
- Change 02_clean.py to the 21 nodes; it still creates lags 1-3 for all variables.
- Discretize with K-Means, fitted on the training years only.
Open problems / questions for teammate:
- RAIN: K-Means bins will not work well with 96% zeros. Use rain yes/no instead?
- How many K-Means bins per variable?
- Who takes which part?

## 2026-11-27, Danilo (step 1 complete)
Done:
- Step 1 complete: 12 clean station DataFrames saved to data/processed/.
- Download (01_load_beijing.py) + clean (02_clean_beijing.py): daily averages, missing rows dropped, per-station z-score standardization.
- 1,320–1,451 days per station, 11 variables.
Next:
- Step 2: run NOTEARS on 1–2 stations and inspect the learned graph.
Open problems / questions for teammate:
-

## 2026-11-26, Danilo (setup)
Done:
- Created the folder structure, CLAUDE.md and the shared docs (handoff, decisions).
Next:
- Step 1A: load Beijing and check shape, columns, stations, missing values.
Open problems / questions for teammate:
- Confirm the topic and the name NOCLUE.
- Agree on who takes which part (data / method / analysis).
    
