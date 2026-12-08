# This script performs cleaning of data for inital EDA as well as analysis of the central question:
# Over the years, has the relationship between race and severity of arrest (type of arrest and use of force included as variables) changed?

import os
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from scipy import stats

input_file = "data/use_of_force.csv"
output_dir = "outputs"

os.makedirs(output_dir, exist_ok=True)

df = pd.read_csv(input_file)

# Clean data for analysis
df.columns = (
    df.columns
    .str.strip()
)

string_columns = [
    "Sex",
    "Race",
    "Subject Role",
    "Block Address",
    "City",
    "Officer Role",
    "Use of Force Level",
    "Use of Force Type",
    "Subject Arrested",
    "Use of Force Reason",
    "Subject Altered State",
]

for column in string_columns:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
    )

# Clean date and create variable "Year"
df["OccurredDate"] = pd.to_datetime(
    df["OccurredDate"],
    errors="coerce"
)

df["Year"] = df["OccurredDate"].dt.year

# Standardize variables
df["Race"] = df["Race"].replace({
    "Unknown": pd.NA,
    "": pd.NA
})

df["Subject Arrested"] = (
    df["Subject Arrested"]
    .str.title()
)

df["Arrested"] = df["Subject Arrested"].map({
    "Yes": 1,
    "No": 0
})

df["Subject Role"] = df["Subject Role"].replace({
    "": pd.NA
})

df["Use of Force Level"] = (
    df["Use of Force Level"]
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# Convert "Not Appl" for missing values since they do not represent the actual force severity level
df["Use of Force Level"] = df["Use of Force Level"].replace({
    "Not Appl": pd.NA
})

# Summarize numerically and clean force level variable
df["Force_Level"] = (
    df["Use of Force Level"]
    .str.extract(r"(\d+)", expand=False)
)

df["Force_Level"] = pd.to_numeric(
    df["Force_Level"],
    errors="coerce"
)


df["Force_Severity"] = pd.cut(
    df["Force_Level"],
    bins=[0, 1, 2, 3, 4],
    labels=[
        "Level 1",
        "Level 2",
        "Level 3",
        "Level 4"
    ],
    include_lowest=True
)

df["Use_of_Force"] = (
    df["Force_Level"]
    .notna()
    .astype(int)
)

# Create a combined arrest/force severity variable
#   1. Not arrested
#   2. Arrested without recorded force
#   3. Arrested with Level 1 force
#   4. Arrested with Level 2 force
#   5. Arrested with Level 3 force
#   6. Arrested with Level 4 force

df["Arrest_Force_Severity"] = "Not Arrested"

df.loc[
    (df["Arrested"] == 1) &
    (df["Force_Level"].isna()),
    "Arrest_Force_Severity"
] = "Arrested - No Recorded Force"

for level in [1, 2, 3, 4]:
    df.loc[
        (df["Arrested"] == 1) &
        (df["Force_Level"] == level),
        "Arrest_Force_Severity"
    ] = f"Arrested - Force Level {level}"


# Save into new vector
analysis_df = df.copy()



# Analysis
# Arrest rate by race over time
arrest_rate = (
    df.groupby(["Year", "Race"])["Arrested"]
    .mean()
    .reset_index()
)

arrest_rate["Arrest_Rate"] = arrest_rate["Arrested"] * 100

plt.figure(figsize=(12, 7))

for race in arrest_rate["Race"].unique():
    race_data = arrest_rate[arrest_rate["Race"] == race]

    plt.plot(
        race_data["Year"],
        race_data["Arrest_Rate"],
        marker="o",
        label=race
    )

plt.title("Arrest Rate by Race Over Time")
plt.xlabel("Year")
plt.ylabel("Arrest Rate (%)")
plt.legend(title="Race")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(output_dir, "arrest-severity_rate_by_race_over_time.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# Use of force rate by race over time
force_rate = (
    df.groupby(["Year", "Race"])["Use_of_Force"]
    .mean()
    .reset_index()
)

force_rate["Force_Rate"] = force_rate["Use_of_Force"] * 100

plt.figure(figsize=(12, 7))

for race in force_rate["Race"].unique():
    race_data = force_rate[force_rate["Race"] == race]

    plt.plot(
        race_data["Year"],
        race_data["Force_Rate"],
        marker="o",
        label=race
    )

plt.title("Use-of-Force Rate by Race Over Time")
plt.xlabel("Year")
plt.ylabel("Use-of-Force Rate (%)")
plt.legend(title="Race")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(output_dir, "arrest-severity_use_of_force_rate_by_race_over_time.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# Average use of force level by race over time
force_severity = (
    df[df["Force_Level"].notna()]
    .groupby(["Year", "Race"])["Force_Level"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(12, 7))

for race in force_severity["Race"].unique():
    race_data = force_severity[
        force_severity["Race"] == race
    ]

    plt.plot(
        race_data["Year"],
        race_data["Force_Level"],
        marker="o",
        label=race
    )

plt.title("Average Use-of-Force Level by Race Over Time")
plt.xlabel("Year")
plt.ylabel("Average Use-of-Force Level")
plt.legend(title="Race")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(output_dir, "arrest-severity_average_force_level_by_race_over_time.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# Force severity distrubtion by race and year
force_distribution = (
    pd.crosstab(
        [df["Year"], df["Race"]],
        df["Force_Severity"],
        normalize="index"
    ) * 100
)

force_distribution = force_distribution.reset_index()

force_distribution = force_distribution.melt(
    id_vars=["Year", "Race"],
    var_name="Force_Severity",
    value_name="Percentage"
)

g = force_distribution.pivot_table(
    index="Year",
    columns=["Race", "Force_Severity"],
    values="Percentage"
)

for race in df["Race"].dropna().unique():

    race_data = force_distribution[
        force_distribution["Race"] == race
    ]

    pivot = race_data.pivot(
        index="Year",
        columns="Force_Severity",
        values="Percentage"
    )

    ax = pivot.plot(
        kind="bar",
        stacked=True,
        figsize=(12, 7)
    )

    plt.title(
        f"Use-of-Force Severity Distribution Over Time: {race}"
    )
    plt.xlabel("Year")
    plt.ylabel("Percentage of Use-of-Force Incidents")
    plt.legend(title="Force Severity")
    plt.tight_layout()

    filename = (
        f"arrest-severity_force_severity_distribution_{race}"
        .replace(" ", "_")
        .replace("/", "_")
        + ".png"
    )

    plt.savefig(
        os.path.join(output_dir, filename),
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# Combined arrest + force severity over time
combined_rate = (
    df.groupby(["Year", "Race", "Arrest_Force_Severity"])
    .size()
    .reset_index(name="Count")
)

combined_rate["Percentage"] = (
    combined_rate.groupby(["Year", "Race"])["Count"]
    .transform(lambda x: x / x.sum() * 100)
)

for race in combined_rate["Race"].dropna().unique():

    race_data = combined_rate[
        combined_rate["Race"] == race
    ]

    pivot = race_data.pivot_table(
        index="Year",
        columns="Arrest_Force_Severity",
        values="Percentage",
        fill_value=0
    )

    ax = pivot.plot(
        kind="bar",
        stacked=True,
        figsize=(13, 7)
    )

    plt.title(
        f"Arrest and Use-of-Force Severity Over Time: {race}"
    )
    plt.xlabel("Year")
    plt.ylabel("Percentage of Incidents")
    plt.legend(
        title="Arrest + Force Severity",
        bbox_to_anchor=(1.02, 1),
        loc="upper left"
    )

    plt.tight_layout()

    filename = (
        f"arrest-severity_force_severity_{race}"
        .replace(" ", "_")
        .replace("/", "_")
        + ".png"
    )

    plt.savefig(
        os.path.join(output_dir, filename),
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# Logistic regression: Race × Year interaction
model_df = df.copy()

model_df["Year"] = pd.to_numeric(
    model_df["Year"],
    errors="coerce"
)

model_df["Race"] = model_df["Race"].astype("string")

model_df = model_df.dropna(
    subset=["Arrested", "Race", "Year"]
).copy()

model_df["Race"] = model_df["Race"].astype(str)

model_df["Year_Centered"] = (
    model_df["Year"] - model_df["Year"].mean()
)


# Combine very small race categories
small_races = [
    "Bi-Racial",
    "Indian",
    "Native American"
]

model_df["Race_Model"] = model_df["Race"].replace(
    small_races,
    "Other"
)


# Print model sample information

print("Observations used:", len(model_df))

print("\nRace categories before combining:")
print(model_df["Race"].value_counts())

print("\nRace categories used in model:")
print(model_df["Race_Model"].value_counts())


# Full logistic regression model
model = smf.logit(
    "Arrested ~ C(Race_Model) * Year_Centered",
    data=model_df
).fit()

print("\nLogistic Regression Results:")
print(model.summary())



# Extract Race × Year interaction terms
interaction_results = model.summary2().tables[1]

interaction_results = interaction_results[
    interaction_results.index.str.contains(
        ":Year_Centered"
    )
]

print("\nRace × Year Interaction Terms:")
print(interaction_results)


# Save interaction terms as CSV
interaction_results.to_csv(
    os.path.join(
        output_dir,
        "arrest-severity_race_year_interaction_terms.csv"
    )
)


# Save full logistic regression results
logistic_results_path = os.path.join(
    output_dir,
    "arrest-severity_logistic_regression_results.txt"
)

with open(logistic_results_path, "w") as f:

    f.write(
        "Logistic Regression: Race × Year and Arrest\n"
    )
    f.write("=" * 70 + "\n\n")

    f.write(
        model.summary().as_text()
    )

    f.write("\n\n")
    f.write(
        "Race × Year Interaction Terms\n"
    )
    f.write("=" * 70 + "\n\n")

    f.write(
        interaction_results.to_string()
    )


# Reduced model without Race × Year interaction
reduced_model = smf.logit(
    "Arrested ~ C(Race_Model) + Year_Centered",
    data=model_df
).fit()


# Full model with Race × Year interaction
full_model = smf.logit(
    "Arrested ~ C(Race_Model) * Year_Centered",
    data=model_df
).fit()


# Likelihood-ratio test
lr_stat = (
    2 * (full_model.llf - reduced_model.llf)
)

df_diff = (
    full_model.df_model - reduced_model.df_model
)

p_value = stats.chi2.sf(
    lr_stat,
    df_diff
)




# Save overall Race × Year interaction test
overall_test_path = os.path.join(
    output_dir,
    "arrest-severity_race_year_interaction_test.txt"
)

with open(overall_test_path, "w") as f:

    f.write(
        "Overall Race × Year Interaction Test\n"
    )
    f.write("=" * 70 + "\n\n")

    f.write(
        f"Likelihood-ratio statistic: {lr_stat:.3f}\n"
    )

    f.write(
        f"Degrees of freedom: {df_diff:.0f}\n"
    )

    f.write(
        f"p-value: {p_value:.6f}\n"
    )


# Save model comparison results
model_comparison_path = os.path.join(
    output_dir,
    "arrest-severity_model_comparison.txt"
)

with open(model_comparison_path, "w") as f:

    f.write(
        "Comparison of Reduced and Full Logistic Regression Models\n"
    )
    f.write("=" * 70 + "\n\n")

    f.write("Reduced Model:\n")
    f.write(
        "Arrested ~ C(Race_Model) + Year_Centered\n\n"
    )

    f.write(
        f"Log-Likelihood: {reduced_model.llf:.4f}\n"
    )

    f.write(
        f"Degrees of freedom: {reduced_model.df_model:.0f}\n\n"
    )

    f.write("Full Model:\n")
    f.write(
        "Arrested ~ C(Race_Model) * Year_Centered\n\n"
    )

    f.write(
        f"Log-Likelihood: {full_model.llf:.4f}\n"
    )

    f.write(
        f"Degrees of freedom: {full_model.df_model:.0f}\n\n"
    )

    f.write("Likelihood-Ratio Test:\n")
    f.write(
        f"LR statistic: {lr_stat:.4f}\n"
    )

    f.write(
        f"Degrees of freedom difference: {df_diff:.0f}\n"
    )

    f.write(
        f"p-value: {p_value:.6f}\n"
    )
