# This file inspect the csv file,
# checks missing file, columns, rows and duplicate rows of the data

import pandas as pd
from pathlib import Path

data_path = Path("data")


for delivery in sorted(data_path.iterdir()):

    print(f"\n========== {delivery.name} ==========")

    for csv_file in delivery.glob("*.csv"):

        print(f"\n--- {csv_file.name} ---")

        df = pd.read_csv(
            csv_file,
            dtype=str,
            keep_default_na=False
        )
        
        # columns and rows
        print(f"\nThis {csv_file.name} file has {len(df.columns)} of columns and {len(df)} of rows (data).\n")
        print(df.columns.tolist())
        
        # missing data in column
        print("\nMissing data:\n")
        #check for the empty or white space and sum of these empty
        missing = df.replace(r"^\s*$", pd.NA, regex=True).isna().sum()
        print(missing)

        # check for identical duplicate data
        print("\nDuplicate rows:")
        duplicate_rows = df.duplicated().sum()
        print(f"Completely identical rows: {duplicate_rows}")
        
        
        print("\n\n")