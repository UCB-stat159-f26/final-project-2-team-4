# INSERT DESCRIPTION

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

# Save percentages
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

# Save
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

