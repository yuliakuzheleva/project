import csv
from pathlib import Path
csv_path = Path(__file__).parent.parent/ "data" / "movies.csv"
with open(csv_path, encoding="utf-8",
    newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)