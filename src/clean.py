import pandas as pd

# Load raw data
df = pd.read_csv("data/raw_fred_data.csv", index_col="date", parse_dates=True)

# Forward-fill FIRST, while the 1st-of-month rows (which hold USREC) still exist
df["recession"] = df["recession"].ffill()

# Now restrict to trading days where yield_spread has data (1976 onward)
df = df.dropna(subset=["yield_spread"])

# Drop any remaining rows with missing data
df = df.dropna()

# Save cleaned version
df.to_csv("data/clean_fred_data.csv")
print(f"Cleaned data: {len(df)} rows, from {df.index.min()} to {df.index.max()}")
print(df.head())
print(df.tail())
print(f"\nRecession days in sample: {int(df['recession'].sum())} of {len(df)} days")
