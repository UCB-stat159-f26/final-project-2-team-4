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

# Plot In Progress
plot_in_progress <- ggplot(
  in_progress,
  aes(x = Priority, y = Percentage)
) +
  geom_point(size = 3) +
  geom_smooth(
    method = "lm",
    se = TRUE
  ) +
  labs(
    title = "Priority Level vs. Percentage of Calls In Progress",
    x = "Priority Level",
    y = "Percentage of Calls In Progress"
  ) +
  theme_minimal()

ggsave(
  file.path(
    output_dir,
    "priority_vs_in_progress_linear_model.png"
  ),
  plot = plot_in_progress,
  width = 8,
  height = 6,
  dpi = 300
)

# Plot Cold Report
plot_cold_report <- ggplot(
  cold_report,
  aes(x = Priority, y = Percentage)
) +
  geom_point(size = 3) +
  geom_smooth(
    method = "lm",
    se = TRUE
  ) +
  labs(
    title = "Priority Level vs. Percentage of Cold Reports",
    x = "Priority Level",
    y = "Percentage of Calls That Are Cold Reports"
  ) +
  theme_minimal()

ggsave(
  file.path(
    output_dir,
    "priority_vs_cold_report_linear_model.png"
  ),
  plot = plot_cold_report,
  width = 8,
  height = 6,
  dpi = 300
)


