from pathlib import Path
import urllib.request
import zipfile
import pandas as pd

raw_dir = Path("data/raw")
raw_dir.mkdir(parents=True, exist_ok=True)

url = "https://archive.ics.uci.edu/static/public/501/beijing+multi+site+air+quality+data.zip"
zip_path = raw_dir / "beijing.zip"
urllib.request.urlretrieve(url, zip_path)       # download (about 8 MB)

with zipfile.ZipFile(zip_path) as z:            # unpack the outer zip
    z.extractall(raw_dir)

for inner in raw_dir.glob("**/*.zip"):          # unpack any zip found inside
    if inner != zip_path:
        with zipfile.ZipFile(inner) as z:
            z.extractall(raw_dir)
            
# Read the 12 station files and stack them into one table
csv_files = sorted(raw_dir.glob("**/PRSA*.csv"))  # one CSV per station
print(len(csv_files), "files found")              # expect 12
df = pd.concat([pd.read_csv(f) for f in csv_files], ignore_index=True)

# print([p.name for p in raw_dir.glob("**/*")]) 

# Data size
print(df.shape)                       # (rows, columns)
print(df.columns.tolist())            # column names
print(df["station"].value_counts())   # rows per station
print(df.isna().sum())                # missing values per column
