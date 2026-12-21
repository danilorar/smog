from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler # for scaling the data before PCA

SEED = 0  # fixed seed for every random step in this script

PROC = Path("data/processed")
df = pd.concat([pd.read_csv(f, index_col="time")
                for f in sorted(PROC.glob("*_train.csv"))])

# PCA requires data to be scaled
X = df.drop(columns=["season", "day"]) 
Xscaled = StandardScaler().fit_transform(X) # put data with mean 0 and std 1, otherwise PCA will be dominated by variables with larger scales

SCALE_PLOT = False 
if SCALE_PLOT:
    # Plot distributions before and after scaling: one smooth curve per variable
    # (only the 11 base variables; the lags have the same distribution as their base variable)
    base_vars = [c for c in X.columns if "_lag" not in c and c != "RAIN"]  # RAIN is 96% zeros: one tall spike that hides the rest
    Xscaled_df = pd.DataFrame(Xscaled, columns=X.columns)  # keep column names for the plot
    sample = X.reset_index(drop=True).sample(5000, random_state=SEED).index  # row numbers; smooth curves are slow on 266k rows, 5000 give the same shape

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    X.iloc[sample][base_vars].plot.kde(ax=axes[0], legend=False)
    axes[0].set_title("Before scaling (CO and PRES far away from the rest)")
    axes[0].set_xlabel("original units")
    axes[0].set_xlim(-50, 4000)
    Xscaled_df.iloc[sample][base_vars].plot.kde(ax=axes[1])
    axes[1].set_title("After scaling (all centred at 0, same spread)")
    axes[1].set_xlabel("standard deviations from the mean")
    axes[1].set_xlim(-4, 6)
    plt.tight_layout()
    plt.show()

# PCA 
pca = PCA().fit(Xscaled)  
cum = pca.explained_variance_ratio_.cumsum()
for n in [5, 10, 15, 20]: 
    print(f"{n:2d} components explain {cum[n-1]:.1%}") 

# Correlation between variables
corr = X.corr().abs()
pairs = corr.where(corr < 1).stack().sort_values(ascending=False)
print(pairs[pairs > 0.95].iloc[::2].head(20)) 

# Plot 1: How much information each number of PCA components explains
# Station label for every row (same order as the concat)
labels = pd.concat([
    pd.Series(f.stem.replace("_train", ""), index=range(len(pd.read_csv(f))))
    for f in sorted(PROC.glob("*_train.csv"))
]).values

scores = pca.transform(Xscaled)[:, :2]          # each hour in PC1/PC2
load = pca.components_[:2].T                    # each column's arrow
idx = np.random.default_rng(SEED).choice(len(scores), 3000, replace=False)

plt.figure(figsize=(9, 7))
sns.scatterplot(x=scores[idx, 0], y=scores[idx, 1], hue=labels[idx],
                s=8, alpha=0.5, palette="tab20")
scale = np.abs(scores[idx]).max() * 0.6 / np.abs(load[:, :2]).max()
for i, col in enumerate(X.columns):
    if "_lag" in col:
        continue                                 # arrows for the 11 base variables only
    plt.arrow(0, 0, load[i, 0]*scale, load[i, 1]*scale, color="black", head_width=0.1)
    plt.text(load[i, 0]*scale*1.1, load[i, 1]*scale*1.1, col)
ev = pca.explained_variance_ratio_
plt.xlabel(f"PC1 ({ev[0]:.1%})"); plt.ylabel(f"PC2 ({ev[1]:.1%})")
plt.legend(markerscale=2, fontsize=7, bbox_to_anchor=(1.01, 1))
plt.tight_layout(); plt.savefig("results/figures/pca_biplot.png", dpi=150); plt.show()

# Plot 2: Correlation between variables
order = sorted(X.columns)
plt.figure(figsize=(12, 10))
sns.heatmap(X[order].corr().abs(), cmap="viridis", vmin=0, vmax=1)
plt.title("Absolute correlation between features")
plt.tight_layout()
plt.savefig("results/figures/03_corr_heatmap.png", dpi=150)
plt.show()



