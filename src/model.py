import pandas as pd
import statsmodels.api as sm

# Load cleaned data
df = pd.read_csv("data/clean_fred_data.csv", index_col="date", parse_dates=True)

# Test several lags (in trading days ~ 21/month) to see which lead time
# gives the strongest predictive relationship
lags_months = [0, 3, 6, 9, 12, 18, 24, 30]
results = []

for lag_m in lags_months:
    lag_days = lag_m * 21  # approx trading days per month
    temp = df.copy()
    temp["spread_lagged"] = temp["yield_spread"].shift(lag_days)
    temp = temp.dropna()

    X = sm.add_constant(temp["spread_lagged"])
    y = temp["recession"]

    model = sm.Logit(y, X).fit(disp=0)
    pseudo_r2 = model.prsquared
    coef = model.params["spread_lagged"]
    pval = model.pvalues["spread_lagged"]

    results.append({
        "lag_months": lag_m,
        "coef": coef,
        "p_value": pval,
        "pseudo_r2": pseudo_r2
    })

results_df = pd.DataFrame(results)
print(results_df.to_string(index=False))
results_df.to_csv("outputs/lag_model_results.csv", index=False)
print("\nSaved results to outputs/lag_model_results.csv")