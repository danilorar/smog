from pathlib import Path
import urllib.request
import zipfile

URL = "https://archive.ics.uci.edu/static/public/501/beijing+multi+site+air+quality+data.zip"
RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)

zip_path = RAW / "beijing.zip"
urllib.request.urlretrieve(URL, zip_path)

with zipfile.ZipFile(zip_path) as z:
    z.extractall(RAW)

# UCI puts a second zip inside the first one
for inner in RAW.glob("*.zip"):
    if inner != zip_path:
        with zipfile.ZipFile(inner) as z:
            z.extractall(RAW)

csvs = sorted(RAW.rglob("*.csv"))
print(len(csvs), "files")
print(csvs[0].name)