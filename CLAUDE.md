# NOCLUE

**NOCLUE: No Data Shared, Graphs Compared**
NOTEARS for Clustered Learning across Unshared Environments.
SSY317 Advanced Probabilistic ML (Chalmers), pair project.

## The project in three lines

1. Each station learns a causal graph W with NOTEARS on its own private data.
2. The server clusters the stations ONCE, before training, on their local graphs (PCA + GMM fitted with EM).
3. Federated NOTEARS rounds then run within each fixed cluster: stations send gradients, never data.

Data: Beijing Multi-Site Air Quality (UCI id 501, 12 stations, 11 variables) first;
synthetic stations with known graphs added last, through the same pipeline.

## How to work with me (most important)

- I write the code myself. Guide me **one step at a time**; do not implement whole scripts or
  create files unless I ask for that specific file.
- When I bring code, fix syntax and clean it up, but keep my structure and naming.
- I find terminal output hard to read. After anything runs, give a **short plain-language summary**:
  what ran, what the key numbers mean, and whether it looks right.
- Explaining code: link each line to its job, with a tiny input and expected output.
- Explaining maths: everyday question first, one small numeric example, then the general formula.

## Folders

| Path | What goes there |
| --- | --- |
| `src/` | the method, as plain Python functions |
| `scripts/` | small runnable scripts, numbered in order (`01_...py`) |
| `data/raw/`, `data/processed/` | downloaded and cleaned data; not committed |
| `results/figures/`, `results/tables/` | outputs used in the report |
| `docs/` | shared notes between teammates (see below) |

## Code rules

- Python 3.11 with numpy, pandas, scikit-learn.
- Method code (NOTEARS, federated rounds, clustering, metrics) takes a list of station tables
  and contains nothing Beijing-specific, so synthetic data can be swapped in later.
## Reproducibility (required by the course)

The submitted code must recreate every figure and table value in the report, so a TA can check them easily.

- Every figure and table in the report is made by a script in `scripts/`, never by hand or only in a notebook.
- Scripts save their output to `results/figures/` or `results/tables/`, named after the script
  (e.g. `03_shd_vs_difference.png` comes from `03_...py`).
- Every random step takes a fixed `seed`, set at the top of each script.
- Data is downloaded by a script, not by hand; nothing in `data/` is edited manually.
- Package versions are pinned in `requirements.txt`.
- The README (written at the end) lists, for each figure and table in the report, the one command that recreates it.

## Working as a pair

AI agents do not share memory between our computers, so these committed files are the shared memory:

- `docs/handoff.md`: read it at the start of every session; add an entry at the top when stopping.
- `docs/decisions.md`: one line for every choice that affects results (lambda, threshold, number of clusters, preprocessing).

Git: one branch per task (`name/short-task`), small commits, pull request before merging to `main`.

## Deadlines

Proposal 3 Dec 2026 · Presentation 11-15 Jan 2027 · Report and code 17 Jan 2027
