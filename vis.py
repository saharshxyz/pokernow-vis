import pandas as pd
import matplotlib.pyplot as plt
import re

# --- Data Loading and Preprocessing ---
log_df = (
    pd.read_csv("data.csv")
    .assign(at=lambda df: pd.to_datetime(df["at"]))
    .sort_values(by="at")
    .loc[lambda df: df["entry"].str.contains("Player stacks:", na=False)]
    .reset_index(drop=True)
)

# --- Data Extraction and Transformation ---
# Use named capture groups ('name', 'stack') for clarity.
pattern = r'"(?P<name>.*?)\s@\s.*?"\s*\((?P<stack>[\d.]+)\)'

# Vectorized extraction of all player-stack matches.
extracted_data = log_df["entry"].str.extractall(pattern)
extracted_data["stack"] = pd.to_numeric(extracted_data["stack"])

# Reshape data from "long" to "wide" format, making player names into columns.
player_stacks_df = (
    extracted_data
    .reset_index(level=1, drop=True)
    .set_index('name', append=True)
    ['stack'].unstack()
)
player_stacks_df.index.name = 'Hand Number'

print(player_stacks_df.head())

# --- Plotting ---
player_stacks_df.plot(figsize=(15, 7), grid=True)

plt.title('Player Stacks Over Time')
plt.xlabel('Hand Number')
plt.ylabel('Stack Size')
plt.legend(title='Player')

plt.show()