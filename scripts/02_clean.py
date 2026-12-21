from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

RAW = Path("data/raw")
VARS = ["PM2.5", "PM10", "SO2", "NO2", "CO", "O3",
        "TEMP", "PRES", "DEWP", "RAIN", "WSPM"]

PROC = Path("data/processed")
PROC.mkdir(exist_ok=True, parents=True)
SPLIT = "2016-03-01"  # split train/test by this date

for f in sorted(RAW.rglob("PRSA_Data_*.csv")): # Process each station file
    df = pd.read_csv(f)
    name = f.stem.split("_")[2]
    df["time"] = pd.to_datetime(df[["year", "month", "day", "hour"]]) # to become 2013, 3, 1, 0 -> 2013-03-01 00:00
    df = df[["time"] + VARS].set_index("time")

    # Lag variables: lag 1 means the previous hour, lag 2 means two hours ago, etc.
    for var in VARS: 
            for k in [1, 2, 3]:
                df[f"{var}_lag{k}"] = df[var].shift(k) # e.g. PM2.5 = [10, 20, 30] -> shift(1) -> [NaN, 10, 20], shift(2) -> [NaN, NaN, 10]
                
    month = df.index.month
    df["season"] = (month % 12) // 3  # 0 winter, 1 spring, 2 summer, 3 autumn
    hour = df.index.hour
    df["day"] = ((hour >= 6) & (hour < 18)).astype(int) # 1 day, 0 night
    
    before = len(df)
    df = df.dropna()
    print(f"{name:15s} kept {len(df)}/{before} ({1 - len(df)/before:.1%} dropped)")
    
    # Split train/test 
    df.to_csv(PROC / f"{name}.csv")  
    df[df.index < SPLIT].to_csv(PROC / f"{name}_train.csv") # Mar 2013 - Feb 2016 for training
    df[df.index >= SPLIT].to_csv(PROC / f"{name}_test.csv") # Mar 2016 - Feb 2017 for testing






    
