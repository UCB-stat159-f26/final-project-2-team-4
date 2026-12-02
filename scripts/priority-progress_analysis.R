# R employs several functions that are not built-in in Python. 
# This secondary analysis script codes for modeling the potential correlation.

# Linear Models:
#   1. Priority -> % In Progress
#   2. Priority -> % Cold Report

library(tidyverse)

input_file <- "data/calls_for_service.csv"
output_dir <- "outputs"

if (!dir.exists(output_dir)) {
  dir.create(output_dir)
}

# Clean
df <- read_csv(input_file, show_col_types = FALSE)

df <- df |>
    filter(
        !is.na(Priority),
        str_trim(Priority) != ""
        ) |>
    mutate(
        Priority = str_remove(Priority, "Level ") |>
        as.numeric()
        ) |>
    filter(!is.na(Priority))

progress_percentages <- df |>
  count(Priority, Progress) |>
  group_by(Priority) |>
  mutate(
    Percentage = n / sum(n) * 100
  ) |>
  ungroup()

in_progress <- progress_percentages |>
  filter(Progress == "In Progress")

cold_report <- progress_percentages |>
  filter(Progress == "Cold Report")

# Linear Model: % In Progress
model_in_progress <- lm(
  Percentage ~ Priority,
  data = in_progress
)

summary(model_in_progress)

# Linear Model: % Cold Report
model_cold_report <- lm(
  Percentage ~ Priority,
  data = cold_report
)

summary(model_cold_report)

# Check Assumptions
plot(model_in_progress, which = 1)
plot(model_in_progress, which = 2)
plot(model_in_progress, which = 3)
plot(model_in_progress, which = 4)

plot(model_cold_report, which = 1)
plot(model_cold_report, which = 2)
plot(model_cold_report, which = 3)
plot(model_cold_report, which = 4)