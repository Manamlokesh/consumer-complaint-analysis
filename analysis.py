"""Consumer complaint trends on SYNTHETIC data (not the real CFPB database)."""
import sqlite3
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(23)
N = 15_000

# --- 1. Generate complaints ---
product = rng.choice(["Credit card", "Checking account", "Mortgage", "Auto loan"], N, p=[.38, .32, .18, .12])
month = rng.choice(pd.period_range("2025-01", "2025-12", freq="M").astype(str), N)
channel = rng.choice(["Web", "Phone", "Branch"], N, p=[.6, .3, .1])
mean_days = pd.Series(product).map({"Credit card": 6, "Checking account": 5, "Mortgage": 12, "Auto loan": 8}).to_numpy()
days = rng.poisson(mean_days)                       # days to respond (assumed)
df = pd.DataFrame(dict(product=product, month=month, channel=channel, response_days=days))
df.to_csv("complaints.csv", index=False)

# --- 2. Analyse with SQL ---
con = sqlite3.connect(":memory:")
df.to_sql("c", con, index=False)
results = {
    "By product": pd.read_sql("SELECT product, COUNT(*) AS complaints, ROUND(AVG(response_days),1) AS avg_days, ROUND(100.0*AVG(response_days>10),1) AS pct_over_10_days FROM c GROUP BY product ORDER BY complaints DESC", con),
    "By channel": pd.read_sql("SELECT channel, COUNT(*) AS complaints FROM c GROUP BY channel ORDER BY complaints DESC", con),
    "By month": pd.read_sql("SELECT month, COUNT(*) AS complaints FROM c GROUP BY month ORDER BY month", con),
}
for name, table in results.items():
    print(name, table, sep="\n")

# --- 3. Chart ---
m = results["By month"]
plt.figure(figsize=(9, 4))
plt.plot(m.month, m.complaints, marker="o")
plt.xticks(rotation=45)
plt.ylim(0)                       # start at zero so changes are not exaggerated
plt.title("Complaints per month (synthetic data)")
plt.savefig("chart.png", dpi=150, bbox_inches="tight")
