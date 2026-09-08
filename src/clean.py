import pandas as pd

# Load raw data
df = pd.read_csv("data/raw_fred_data.csv", index_col="date", parse_dates=True)

# Restrict to dates where yield_spread actually has data (1976 onward)
df = df.dropna(subset=["yield_spread"])

# Forward-fill recession indicator so every day has that month's value
df["recession"] = df["recession"].ffill()

# Drop any remaining rows with missing data (e.g. leading days before first USREC value)
df = df.dropna()

# Save cleaned version
df.to_csv("data/clean_fred_data.csv")
print(f"Cleaned data: {len(df)} rows, from {df.index.min()} to {df.index.max()}")
print(df.head())
print(df.tail())
print(f"\nRecession months in sample: {int(df['recession'].sum())} of {len(df)} days")