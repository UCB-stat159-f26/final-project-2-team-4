# This script performs cleaning of data for inital EDA as well as analysis of the central question:
# Is there a relationship between officer initiated calls and the call type?
import os
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

input_file = "data/calls_for_service.csv"
output_dir = "outputs"

os.makedirs(output_dir, exist_ok=True)

df = pd.read_csv(input_file)

# Clean
df = df.dropna(subset=["Source", "Call_Type"])

df["Source"] = df["Source"].astype(str).str.strip()
df["Call_Type"] = df["Call_Type"].astype(str).str.strip()

df = df[
    (df["Source"] != "") &
    (df["Call_Type"] != "")
]

# Create Officer_Initiated variable

# 1 = Officer Initiated
# 0 = Not Officer Initiated

df["Officer_Initiated"] = (
    df["Source"].str.lower() == "officer initiated"
).astype(int)

df["Initiated_By_Officer"] = df["Officer_Initiated"].map({
    1: "Officer Initiated",
    0: "Other Source"
})

# Create contingency table
source_call_type = pd.crosstab(
    df["Call_Type"],
    df["Initiated_By_Officer"]
)

source_call_type.to_csv(
    os.path.join(
        output_dir,
        "officer_initiated_counts_by_call_type.csv"
    )
)


# Calculate percentage of officer-initiated calls for each call type
officer_percentage = (
    df.groupby("Call_Type")["Officer_Initiated"]
    .mean()
    .mul(100)
    .sort_values(ascending=False)
)

officer_percentage_df = (
    officer_percentage
    .reset_index()
    .rename(columns={
        "Officer_Initiated": "Percent_Officer_Initiated"
    })
)

officer_percentage_df.to_csv(
    os.path.join(
        output_dir,
        "officer_initiated_percentage_by_call_type.csv"
    ),
    index=False
)


# Chi-square test of independence

# Table includes the following:
#    rows = Call Type
#    columns = Officer Initiated / Other Source
chi_table = pd.crosstab(
    df["Call_Type"],
    df["Initiated_By_Officer"]
)

chi2, p_value, degrees_of_freedom, expected = chi2_contingency(
    chi_table
)

# Calculate Cramer's V as a measure of association
n = chi_table.to_numpy().sum()

min_dimension = min(
    chi_table.shape[0] - 1,
    chi_table.shape[1] - 1
)

cramers_v = (
    (chi2 / n) / min_dimension
) ** 0.5

results_file = os.path.join(
    output_dir,
    "officer_initiated_chi_square_results.txt"
)

with open(results_file, "w") as file:

    file.write("Relationship Between Officer-Initiated Calls and Call Type\n")
    file.write("=" * 60 + "\n\n")

    file.write(f"Number of observations: {n}\n")
    file.write(f"Chi-square statistic: {chi2:.4f}\n")
    file.write(f"Degrees of freedom: {degrees_of_freedom}\n")
    file.write(f"P-value: {p_value:.6f}\n")
    file.write(f"Cramer's V: {cramers_v:.4f}\n\n")

    file.write("Interpretation:\n")

    if p_value < 0.05:
        file.write(
            "There is a statistically significant association between "
            "call type and whether the call was officer initiated "
            "(p < 0.05).\n"
        )
    else:
        file.write(
            "There is not enough statistical evidence to conclude that "
            "call type and whether the call was officer initiated are "
            "associated (p >= 0.05).\n"
        )

# Graph Percentage of Officer-Initiated Calls by Call Type

officer_percentage_sorted = officer_percentage.sort_values()

fig_height = max(10, len(officer_percentage_sorted) * 0.45)

plt.figure(figsize=(12, fig_height))

officer_percentage_sorted.plot(
    kind="barh"
)

plt.title(
    "Percentage of Calls That Were Officer Initiated by Call Type"
)
plt.xlabel("Percentage of Calls That Were Officer Initiated")
plt.ylabel("Call Type")
plt.tick_params(
    axis="y",
    labelsize=9
)

plt.tight_layout()

percentage_chart = os.path.join(
    output_dir,
    "officer_initiated_percentage_by_call_type.png"
)

plt.savefig(
    percentage_chart,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Graph normalized stacked chart

percentage_table = pd.crosstab(
    df["Call_Type"],
    df["Initiated_By_Officer"],
    normalize="index"
) * 100

if "Officer Initiated" in percentage_table.columns:
    percentage_table = percentage_table.sort_values(
        "Officer Initiated"
    )

fig_height = max(12, len(percentage_table) * 0.45)

ax = percentage_table.plot(
    kind="barh",
    stacked=True,
    figsize=(12, fig_height)
)

plt.title(
    "Call Type by Source of Call"
)
plt.xlabel("Percentage of Calls")
plt.ylabel("Call Type")
plt.xlim(0, 100)

plt.tick_params(
    axis="y",
    labelsize=8
)

plt.legend(
    title="Source",
    loc="lower right"
)

plt.tight_layout()

stacked_chart = os.path.join(
    output_dir,
    "officer_initiated_by_call_type_100_percent_stacked.png"
)

plt.savefig(
    stacked_chart,
    dpi=300,
    bbox_inches="tight"
)

plt.close()