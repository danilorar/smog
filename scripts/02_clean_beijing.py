from pathlib import Path
import pandas as pd

VARS = ["PM2.5", "PM10", "SO2", "NO2", "CO", "O3",
        "TEMP", "PRES", "DEWP", "RAIN", "WSPM"]   # the 11 graph nodes

raw_dir = Path("data/raw")
csv_files = sorted(raw_dir.glob("**/PRSA*.csv"))
df = pd.concat([pd.read_csv(f) for f in csv_files], ignore_index=True)

# Keep only stations, date, and 11 variables of interest
df = df[["station", "year", "month", "day"] + VARS]

# Remove missing values
before = df.groupby("station").size()
df = df.dropna() 
after = df.groupby("station").size()
# print(pd.DataFrame({"before": before, "after": after,
#                      "dropped_%": (100 * (1 - after / before)).round(1)}))

# Daily averages
daily = df.groupby(["station", "year", "month", "day"])[VARS].mean().reset_index()

# Standardize 11 variables (mean=0, std=1) per station 
out_dir = Path("data/processed")
out_dir.mkdir(parents=True, exist_ok=True)

for station, group in daily.groupby("station"):
    X = group[VARS]    # One row per day, one col per variable
    X_std = (X - X.mean()) / X.std()
    X_std.to_csv(out_dir / f"{station}.csv", index=False)   
    
check = pd.read_csv(out_dir / "Dingling.csv")
print(check.shape)  # (rows, columns)
print(check.mean().round(2))
print(check.std().round(2))


