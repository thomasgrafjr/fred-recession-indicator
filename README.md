\# Yield Curve Inversions as a Recession Predictor



Tests whether the 10Y-2Y Treasury yield spread predicts NBER recessions, 

and finds the lead time where the relationship is strongest.



\## Finding



The spread is a significant predictor of recessions, and the strongest 

relationship shows up at an 18-month lag (pseudo-R² = 0.21). That lines up 

with the usual 12-18 month rule of thumb for yield curve inversions.



| Lag (months) | Coefficient | Pseudo-R² |

|---|---|---|

| 0  | +0.115 | 0.002 |

| 6  | -0.750 | 0.058 |

| 12 | -1.475 | 0.178 |

| 18 | -1.666 | 0.214 |

| 24 | -1.355 | 0.161 |

| 30 | -1.267 | 0.147 |



!\[Yield spread vs recessions](outputs/yield\_spread\_chart.png)

!\[Predictive power by lag](outputs/pseudo\_r2\_by\_lag.png)



\## Data



\- 10Y-2Y Treasury spread (`T10Y2Y`), daily, from FRED

\- NBER recession indicator (`USREC`), monthly, from FRED, forward-filled to daily



\## How it works



1\. `fetch\_data.py` pulls both series from the FRED API

2\. `clean.py` aligns them to daily frequency, restricted to 1976+ where both exist

3\. `model.py` fits logistic regressions at lags of 0-30 months to find where the 

&#x20;  relationship peaks

4\. `visualize.py` charts the spread against recessions, and R² by lag



\## Setup



\\```

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

\\```



Get a free FRED API key and put it in a `.env` file:

\\```

FRED\_API\_KEY=your\_key\_here

\\```



\## Running it



\\```

python src/fetch\_data.py

python src/clean.py

python src/model.py

python src/visualize.py

\\```



\## Caveats



The R² numbers are statistically significant but not huge in absolute terms — 

this isn't a standalone recession-timing model, and it's only tested in-sample, 

not as an actual forecast.

