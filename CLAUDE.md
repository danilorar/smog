# Smog: clustered Bayesian networks for Beijing air quality

SSY317 Advanced Probabilistic ML (Chalmers), pair project (Sebastian Musikka, Danilo Rameschandra).
Based on Ferreira et al. (Bayesian networks for rainfall in Rio de Janeiro).

## The project in three lines

1. Each station learns its own discrete Bayesian network (hill climbing + BIC, bootstrap consensus).
2. The stations are clustered on their networks (K-Medoids with SHD on CPDAGs).
3. Networks are merged per cluster (majority vote, or Puerta et al. fusion) and compared to local and pooled networks.

Research question: does fusing stations with similar structure beat one shared network or purely local learning?

## Data and preprocessing

- Beijing Multi-Site Air Quality (UCI id 501): 12 stations, hourly, Mar 2013 to Feb 2017.
- 11 variables: PM2.5, PM10, SO2, NO2, CO, O3, TEMP, PRES, DEWP, RAIN, WSPM.
- Drop rows with missing values.
- Add lag 1 h for the 6 pollutants, RAIN and WSPM (no lags for TEMP, PRES, DEWP), plus season
  and day/night: 21 nodes. Reasons in `docs/decisions.md`.
- PCA to find redundant features.
- Split in time: first 3 years train, last year test.
- Discretize with K-Means, fitted on the training years only.

## Method steps

1. Local learning per station: bootstrap samples, hill climbing with BIC on each,
   keep arrows found in at least 85% of runs.
2. Constraints (blacklist): season and day/night are root nodes; a lag-1 node cannot have
   a current-hour node as parent (no arrows back in time). If violated, update blacklist and relearn.
3. Fit probability tables by maximum likelihood (counts).
4. Cluster stations: K-Medoids, distance = SHD between CPDAGs. Fallback: K-Means on the data.
5. Merge per cluster: majority vote, remove arrows that create cycles. Alternative: Puerta et al.
   Each station then fits the merged structure's tables on its own data (no raw data shared).
6. Evaluate on the test year: hide one variable at a time and predict it. Compare local, cluster
   and pooled networks with ROC, accuracy, precision, recall, F1.

## How to work with me (most important)

- I write the code myself. Guide me **one step at a time** and show code as short snippets I can
  copy line by line. Do not implement whole scripts or create files unless I ask for that file.
- When I bring code, fix syntax and clean it up, but keep my structure and naming.
- I find terminal output hard to read. After anything runs, give a **short plain-language summary**:
  what ran, what the key numbers mean, and whether it looks right.
- Explaining code: link each line to its job, with a tiny input and expected output.
- Explaining maths: everyday question first, one small numeric example, then the general formula.
- Keep answers simple.

## Folders

| Path | What goes there |
| --- | --- |
| `src/` | the method, as plain Python functions |
| `scripts/` | small runnable scripts, numbered in order (`01_...py`) |
| `data/raw/`, `data/processed/` | downloaded and cleaned data; not committed |
| `results/figures/`, `results/tables/` | outputs used in the report |
| `docs/` | shared notes between teammates |

## Code rules

- Python 3.12 with numpy, pandas, scikit-learn, pgmpy (structure learning, BIC, inference).
- Method code (learning, clustering, merging, evaluation) takes a list of station tables and
  contains nothing Beijing-specific.

## Reproducibility (required by the course)

- Every figure and table in the report is made by a script in `scripts/`.
- Scripts save output to `results/figures/` or `results/tables/`, named after the script.
- Every random step takes a fixed `seed`, set at the top of each script.
- Data is downloaded by a script; nothing in `data/` is edited by hand.
- Package versions pinned in `requirements.txt`.
- The README (written at the end) lists one command per figure and table.

## Working as a pair

- `docs/handoff.md`: read at the start of every session; add an entry at the top when stopping.
- `docs/decisions.md`: one line per choice that affects results (bootstrap count, 85% threshold,
  number of K-Means bins, number of clusters, PCA cut-off).

Git: one branch per task (`name/short-task`), small commits, pull request before merging to `main`.

## Deadlines

Presentation 11-15 Jan 2027 · Report and code 17 Jan 2027
