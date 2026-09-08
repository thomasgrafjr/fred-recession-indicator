import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_fred_data.csv", index_col="date", parse_dates=True)
lag_results = pd.read_csv("outputs/lag_model_results.csv")

# --- Chart 1: Yield spread with recession bars ---
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(df.index, df["yield_spread"], color="steelblue", linewidth=1)
ax.axhline(0, color="black", linewidth=0.8, linestyle="--")

# Shade recession periods
in_recession = df["recession"] == 1
ax.fill_between(df.index, ax.get_ylim()[0], ax.get_ylim()[1],
                 where=in_recession, color="gray", alpha=0.3, label="Recession")

ax.set_title("10Y-2Y Treasury Yield Spread vs. NBER Recessions")
ax.set_ylabel("Yield Spread (%)")
ax.set_xlabel("Date")
ax.legend()
plt.tight_layout()
plt.savefig("outputs/yield_spread_chart.png", dpi=150)
print("Saved outputs/yield_spread_chart.png")
plt.close()

# --- Chart 2: Pseudo-R2 by lag ---
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(lag_results["lag_months"], lag_results["pseudo_r2"], marker="o", color="darkred")
ax.set_title("Predictive Power of Yield Spread by Lag Length")
ax.set_xlabel("Lag (months)")
ax.set_ylabel("Pseudo R-squared")
plt.tight_layout()
plt.savefig("outputs/pseudo_r2_by_lag.png", dpi=150)
print("Saved outputs/pseudo_r2_by_lag.png")
plt.close()