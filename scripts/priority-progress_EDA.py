# This script performs cleaning of data for inital EDA as well as analysis of the central question:
# Are there any correlations between the level of priority and the progress of the report?

import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress, t
import statsmodels.api as sm
from assumption_plots.assumption_plot_1 import plot_residuals_vs_fitted
from assumption_plots.assumption_plot_2 import plot_normal_qq
from assumption_plots.assumption_plot_3 import plot_scale_location
from assumption_plots.assumption_plot_4 import plot_residuals_vs_leverage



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

chart_file = os.path.join(output_dir, "priority-prgress_priority_vs_progress.png")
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
    "priority-progress_priority_vs_progress_normalized.png"
)

plt.savefig(normalized_chart_file, dpi=300)
plt.close()

# Linear Models
#   1. Priority -> % In Progress
#   2. Priority -> % Cold Report


progress_percentages = (
    df.groupby(["Priority", "Progress"])
    .size()
    .groupby(level=0)
    .transform(lambda x: x / x.sum() * 100)
    .reset_index(name="Percentage")
)

in_progress = progress_percentages[
    progress_percentages["Progress"] == "In Progress"
].copy()

cold_report = progress_percentages[
    progress_percentages["Progress"] == "Cold Report"
].copy()

# Linear Model: % In Progress
x_in_progress = in_progress["Priority"]
y_in_progress = in_progress["Percentage"]

model_in_progress = linregress(
    x_in_progress,
    y_in_progress
)

# Predicted values
in_progress["Predicted"] = (
    model_in_progress.intercept
    + model_in_progress.slope * x_in_progress
)

# Linear Model: % Cold Report
x_cold_report = cold_report["Priority"]
y_cold_report = cold_report["Percentage"]

model_cold_report = linregress(
    x_cold_report,
    y_cold_report
)

# Predicted values
cold_report["Predicted"] = (
    model_cold_report.intercept
    + model_cold_report.slope * x_cold_report
)

# Save Statistics
linear_results_file = os.path.join(
    output_dir,
    "priority-progress_linear_model_results.txt"
)

with open(linear_results_file, "w") as file:

    file.write("Linear Models: Priority and Progress\n")
    file.write("=" * 60 + "\n\n")

    file.write("MODEL 1: Priority -> % In Progress\n")
    file.write("-" * 60 + "\n")
    file.write(
        f"Slope: {model_in_progress.slope:.4f}\n"
    )
    file.write(
        f"Intercept: {model_in_progress.intercept:.4f}\n"
    )
    file.write(
        f"R-squared: {model_in_progress.rvalue ** 2:.4f}\n"
    )
    file.write(
        f"P-value: {model_in_progress.pvalue:.6f}\n"
    )
    file.write(
        f"Standard error: {model_in_progress.stderr:.4f}\n\n"
    )

    file.write("MODEL 2: Priority -> % Cold Report\n")
    file.write("-" * 60 + "\n")
    file.write(
        f"Slope: {model_cold_report.slope:.4f}\n"
    )
    file.write(
        f"Intercept: {model_cold_report.intercept:.4f}\n"
    )
    file.write(
        f"R-squared: {model_cold_report.rvalue ** 2:.4f}\n"
    )
    file.write(
        f"P-value: {model_cold_report.pvalue:.6f}\n"
    )
    file.write(
        f"Standard error: {model_cold_report.stderr:.4f}\n"
    )

# Plot Priority vs. % In Progress
# Create smooth x-values for the regression line
x_line_in_progress = np.linspace(
    x_in_progress.min(),
    x_in_progress.max(),
    100
)

y_line_in_progress = (
    model_in_progress.intercept
    + model_in_progress.slope * x_line_in_progress
)

# Calculate confidence interval for smooth x-values
n = len(x_in_progress)
x_mean = np.mean(x_in_progress)

residuals = (
    y_in_progress
    - (
        model_in_progress.intercept
        + model_in_progress.slope * x_in_progress
    )
)

residual_std = np.sqrt(
    np.sum(residuals ** 2) / (n - 2)
)

ssx = np.sum(
    (x_in_progress - x_mean) ** 2
)

t_value = t.ppf(
    0.975,
    df=n - 2
)

se_fit = residual_std * np.sqrt(
    1 / n
    + (x_line_in_progress - x_mean) ** 2 / ssx
)

lower_line_in_progress = (
    y_line_in_progress - t_value * se_fit
)

upper_line_in_progress = (
    y_line_in_progress + t_value * se_fit
)

plt.figure(figsize=(8, 6))

plt.scatter(
    x_in_progress,
    y_in_progress,
    s=60,
    label="Observed data"
)

plt.plot(
    x_line_in_progress,
    y_line_in_progress,
    label=(
        f"Linear model "
        f"(R² = {model_in_progress.rvalue ** 2:.3f})"
    )
)

plt.fill_between(
    x_line_in_progress,
    lower_line_in_progress,
    upper_line_in_progress,
    alpha=0.2,
    label="95% confidence interval"
)

plt.title(
    "Priority Level vs. Percentage of Calls In Progress"
)

plt.xlabel("Priority Level")
plt.ylabel("Percentage of Calls In Progress")

plt.xticks(
    sorted(x_in_progress)
)

plt.legend()

plt.tight_layout()

in_progress_chart = os.path.join(
    output_dir,
    "priority-progress_in_progress_linear_model.png"
)

plt.savefig(
    in_progress_chart,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Plot Priority vs % Cold Report
# Create smooth x-values for the regression line
x_line_cold_report = np.linspace(
    x_cold_report.min(),
    x_cold_report.max(),
    100
)

y_line_cold_report = (
    model_cold_report.intercept
    + model_cold_report.slope * x_line_cold_report
)

# Calculate confidence interval
n = len(x_cold_report)
x_mean = np.mean(x_cold_report)

residuals = (
    y_cold_report
    - (
        model_cold_report.intercept
        + model_cold_report.slope * x_cold_report
    )
)

residual_std = np.sqrt(
    np.sum(residuals ** 2) / (n - 2)
)

ssx = np.sum(
    (x_cold_report - x_mean) ** 2
)

t_value = t.ppf(
    0.975,
    df=n - 2
)

se_fit = residual_std * np.sqrt(
    1 / n
    + (x_line_cold_report - x_mean) ** 2 / ssx
)

lower_line_cold_report = (
    y_line_cold_report - t_value * se_fit
)

upper_line_cold_report = (
    y_line_cold_report + t_value * se_fit
)

plt.figure(figsize=(8, 6))

plt.scatter(
    x_cold_report,
    y_cold_report,
    s=60,
    label="Observed data"
)

plt.plot(
    x_line_cold_report,
    y_line_cold_report,
    label=(
        f"Linear model "
        f"(R² = {model_cold_report.rvalue ** 2:.3f})"
    )
)

plt.fill_between(
    x_line_cold_report,
    lower_line_cold_report,
    upper_line_cold_report,
    alpha=0.2,
    label="95% confidence interval"
)

plt.title(
    "Priority Level vs. Percentage of Cold Reports"
)

plt.xlabel("Priority Level")
plt.ylabel(
    "Percentage of Calls That Are Cold Reports"
)

plt.xticks(
    sorted(x_cold_report)
)

plt.legend()

plt.tight_layout()

cold_report_chart = os.path.join(
    output_dir,
    "priority-progress_cold_report_linear_model.png"
)

plt.savefig(
    cold_report_chart,
    dpi=300,
    bbox_inches="tight"
)

plt.close()



# Run functions to graph assumptions of linear models

# In progress
# From R: plot = 1, residuals vs fitted
X_in_progress = sm.add_constant(x_in_progress)

statsmodels_in_progress = sm.OLS(
    y_in_progress,
    X_in_progress
).fit()

plot_residuals_vs_fitted(
    statsmodels_in_progress,
    output_file=os.path.join(
        output_dir,
        "priority-progress_in_progress_residuals_vs_fitted.png"
    )
)

# From R: plot = 2, normal Q-Q
plot_normal_qq(
    statsmodels_in_progress,
    output_file=os.path.join(
        output_dir,
        "priority-progress_in_progress_normal_qq.png"
    )
)


# From R: plot = 3, scale-location
plot_scale_location(
    statsmodels_in_progress,
    output_file=os.path.join(
        output_dir,
        "priority-progress_in_progress_scale_location.png"
    )
)

# From R: plot = 4, residuals vs leverage
plot_residuals_vs_leverage(
    statsmodels_in_progress,
    output_file=os.path.join(
        output_dir,
        "priority-progress_in_progress_residuals_vs_leverage.png"
    )
)



# Cold reports
# From R: plot = 1, residuals vs fitted
X_cold_report = sm.add_constant(x_cold_report)

statsmodels_cold_report = sm.OLS(
    y_cold_report,
    X_cold_report
).fit()

plot_residuals_vs_fitted(
    statsmodels_cold_report,
    output_file=os.path.join(
        output_dir,
        "priority-progress_cold_report_residuals_vs_fitted.png"
    )
)

# From R: plot = 2, normal Q-Q
plot_normal_qq(
    statsmodels_cold_report,
    output_file=os.path.join(
        output_dir,
        "priority-progress_cold_report_normal_qq.png"
    )
)

# From R: plot = 3, scale-location
plot_scale_location(
    statsmodels_cold_report,
    output_file=os.path.join(
        output_dir,
        "priority-progress_cold_report_scale_location.png"
    )
)

# From R: plot = 4, residuals vs leverage
plot_residuals_vs_leverage(
    statsmodels_cold_report,
    output_file=os.path.join(
        output_dir,
        "priority-progress_cold_report_residuals_vs_leverage.png"
    )
)