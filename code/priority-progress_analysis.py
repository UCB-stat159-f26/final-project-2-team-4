# This script performs cleaning of data for inital EDA as well as analysis of the central question:
# Are there any correlations between the level of priority and the progress of the report?

import os
import pandas as pd
import matplotlib.pyplot as plt

input_file = "data/calls_for_service.csv"
output_dir = "outputs"

os.makedirs(output_dir, exist_ok=True)

df = pd.read_csv(input_file)

# Clean
df = df.dropna(subset=["Priority"])
df = df[df["Priority"].astype(str).str.strip() != ""]
df["Priority"] = (
    df["Priority"]
    .astype(str)
    .str.replace("Level ", "", regex=False)
)
df["Priority"] = pd.to_numeric(df["Priority"], errors="coerce")
df = df.dropna(subset=["Priority"])
df["Priority"] = df["Priority"].astype(int)


# Create a table comparing Priority Level and Progress
priority_progress = pd.crosstab(
    df["Priority"],
    df["Progress"]
)

# Create a stacked bar chart
ax = priority_progress.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 6)
)

plt.title("Priority Level Compared to Progress")
plt.xlabel("Priority Level")
plt.ylabel("Number of Calls")
plt.xticks(rotation=0)
plt.legend(title="Progress")
plt.tight_layout()

chart_file = os.path.join(output_dir, "priority_vs_progress.png")
plt.savefig(chart_file, dpi=300)
plt.close()




# Create a stacked normalized bar chart
priority_progress_normalized = (
    priority_progress
    .div(priority_progress.sum(axis=1), axis=0)
    * 100
)

priority_progress_normalized.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 6)
)

plt.title("Normalized Priority Level Compared to Progress")
plt.xlabel("Priority Level")
plt.ylabel("Percentage of Calls")
plt.xticks(rotation=0)
plt.ylim(0, 100)
plt.legend(title="Progress")

normalized_chart_file = os.path.join(
    output_dir,
    "priority_vs_progress_normalized.png"
)

plt.savefig(normalized_chart_file, dpi=300)
plt.close()