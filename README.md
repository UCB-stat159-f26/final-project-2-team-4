# Final Project

| Name          | Affiliation                  |
|---------------|------------------------------|
| Maggie Dong        | University of California, Berkeley               |
| María José Abascal Miguel   | University of California, Berkeley |
| Talia Nguyen  | University of California, Berkeley |

---
## Introduction and Motivation

This project aims to perform analyses of questions based on data from the Berkeley Police Department (BPD). The BPD stores this data in their [Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/search). We are specifically looking to perform analysis on our pre-registration questions based on the data sets for **Calls for Service**, **Use of Force** and **Arrests**. 


## Quasi Pre-Registration

### Data and Questions

We plan to use the three data sets not used in Project 2, which include **Calls for Service**, **Use of Force**, and **Crime Data (Arrests)**. Data dictionaries for each of these datasets are located in the `data/` directory. The data can be downloaded from scripts in `scripts/helper_code/`.

Our initial research questions include:

- Are there any correlations between the level of priority and the progress of the report?
- Is there a relationship between officer initiated calls and the call type?
- Over the years, has the relationship between race and severity of arrest (type of arrest and use of force included as variables) changed?
- Is there a relationship between the types of force used and the types of arrests made?
- How do the types of calls for service vary across different geographic areas?
- Who are the people arrested multiple times by BPD between October 8 and November 5, 2026, and how do their charges compare with those of people arrested only once? Note: the arrests data only covers October 31 – November 25, 2026, so the multiple arrests analysis uses that period instead.
- Is there more racial profiling occurring at night? Are there correlations between demographics and time of day that certain police interactions occur?


### Expected Challenges

There are many expected challenges in answering these questions. With several of our questions, there are multiple data sets that are needed to answer the questions, and making sure that they are cleaned in such ways for clean and concise analyses. 

Additionally, we may need to use linear modeling to help guide our responses, in which we would need to prove the assumptions for linear modeling.

---

## Functions

The project includes reusable Python functions stored in separate scripts within the `scripts/` directory, mainly in the `arrest_charges/` and `assumption_plots/` directories within. These functions are used throughout the project's analyses to handle tasks such as data cleaning, transformation, statistical analysis, and visualization. 

The functions and their locations:

- `assumption_plot_1.py`: located in `scripts/assumption_plots/`
- `assumption_plot_2.py`: located in `scripts/assumption_plots/` 
- `assumption_plot_3.py`: located in `scripts/assumption_plots/` 
- `assumption_plot_4.py`: located in `scripts/assumption_plots/`
- `charges.py`: located in `scripts/arrest_charges`
- `daylight.py`: located in `scripts/`
- `row_percentages`: located in `scripts/analysis_utils/percentages.py`. 

The tests associated with these functions are located in the `tests/` directory.

### Arrest charges (`scripts/arrest_charges/charges.py`)

Functions used in `multiple-arrests_analysis.ipynb` to parse the charges in the arrests data, where all the charges of an arrest are stored in one cell.

- `split_charges(statutes)`: splits the text with the charges of one arrest (separated by ";") into a list of individual charges. Returns an empty list if the value is missing.
- `classify_charge_level(charge)`: classifies one charge as "Felony", "Misdemeanor" or "Infraction" based on its suffix ("- F", "(F)", "- M", "(M)", "- I", "(I)"), or "Unspecified" if it has no suffix. Subsections of the statute, such as "(A)", are not confused with a level.

Example:

    from arrest_charges.charges import split_charges, classify_charge_level

    split_charges("211; 1203.2 - F; 11377 (A) - M")
    # ['211', '1203.2 - F', '11377 (A) - M']

    classify_charge_level("11377 (A) - M")
    # 'Misdemeanor'

### Daylight classification (`scripts/daylight.py`)

Functions used in `race-profiling_analysis.ipynb` to classify events as happening in daylight or in the dark, using sun times for Berkeley computed with the `astral` package.

- `get_sun_times(dates)`: returns a table with dawn, sunrise, sunset and dusk (civil twilight) in Berkeley for each date, in local time (America/Los_Angeles), so daylight saving time changes are taken into account.
- `classify_light(df, time_col)`: adds the sun times and a `Light` column to a data frame with a timezone-aware datetime column. `Light` is "Daylight" (between sunrise and sunset), "Dark" (before dawn or after dusk) or "Twilight" (otherwise).

Tests for these functions are in `tests/test_arrest_charges.py` and `tests/test_daylight.py`. All tests can be run from the repository root with `make test`, or directly with:

    PYTHONPATH=scripts python -m pytest tests/

### Assumption functions (`scripts/assumption_plots/`)

Functions used in `priority-progress_EDA.py` for the analyses in `priority-progress_analysis.ipynb` to plot assumption graphs based off of OLS models created.


- `plot_residuals_vs_fitted(model, output_file=None)`: from `assumption_plot_1.py`; creates a diagnostic plot using the model's fitted values and standardized residuals. A LOWESS smoothing line is added to help identify patterns in the residuals, and a horizontal reference line at zero is included
- `plot_normal_qq(model, output_file=None)`: from `assumption_plot_2.py`; creates a Normal Q-Q plot using the model's standardized residuals and compares them with theoretical normal quantiles. A reference line is added to help assess whether the residuals approximately follow a normal distribution
- `plot_scale_location(model, output_file=None)`: from `assumption_plot_3.py`; creates a Scale-Location plot using the square root of the absolute standardized residuals against the model's fitted values. A LOWESS smoothing curve is included to help identify patterns in the spread of the residuals and assess whether the constant-variance assumption is reasonable
- `plot_residuals_vs_leverage(model, output_file=None)`: from `assumption_plot_4.py`; creates a diagnostic plot of standardized residuals against leverage values. The points are represented using Cook's distance to help identify observations that may have unusually high leverage or influence on the fitted regression model

All plots from the functions can optionally be saved to a specified output file and the generated Matplotlib figure is returned.

These can be called via the following example:

    from assumption_plots.assumption_plot_1 import plot_residuals_vs_fitted
    from assumption_plots.assumption_plot_2 import plot_normal_qq
    from assumption_plots.assumption_plot_3 import plot_scale_location
    from assumption_plots.assumption_plot_4 import plot_residuals_vs_leverage

    # 1. Residuals vs. Fitted
    fig1 = plot_residuals_vs_fitted(model)

    # 2. Normal Q-Q
    fig2 = plot_normal_qq(model)

    # 3. Scale-Location
    fig3 = plot_scale_location(model)

    # 4. Residuals vs. Leverage
    fig4 = plot_residuals_vs_leverage(model)
    

Tests for these functions are in `tests/assumption_plot_1.py`, `tests/assumption_plot_2.py`, `tests/assumption_plot_3.py`, and `tests/assumption_plot_4.py`. All tests can be run from the repository root with `make test`, or directly with:

    PYTHONPATH=scripts python -m pytest tests/

### Row Percentages

Functions used to convert a DataFrame containing nonnegative numerical counts and returns it as DataFrame of row-wise percentages. The original row and column labels are preserved.

Example usage includes the following:

    from analysis_utils.percentages import row_percentages

    counts = pd.DataFrame({
        "Category A": [20, 30],
        "Category B": [30, 10],
        "Category C": [50, 60]})

    percentages = row_percentages(counts)

    print(percentages)

Testing for this function is located in the `tests/` directory as `test_percentages.py`. The test can be run from the repository root with `make test`, or directly with:

    PYTHONPATH=scripts python -m pytest tests/



## Reproducibility

### Environment

This project uses a Conda environment to manage its Python dependencies, ensuring that the analyses can be reproduced consistently. The environment congifuation is provided in `environment.yml`, and it includes the packages required to run the notebooks, analyses, and tests.

To create or update the environment locally, run:

    make env


### Binder

This project can be run interactively using **Binder**, which provides a temporary cloud-based environment with the project's dependencies already installed. Click the Binder badge below to launch the project and explore the notebooks without needing to install the environment locally.

[![Launch Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-2-team-4/HEAD)


### Makefile

The following make commands can be used to set up the environment, run the project, test the code, and clean generated files.


Create or update the Conda environment:

    make env

Run all notebooks and build the final PDF:

    make all

Run the tests for the project functions:

    make test

Remove generated output files, including the final PDF:

    make clean



---

## Working Flow

The project uses a reproducible workflow, beginning with downloading the Berkeley Police Department datasets. Then, it goes through data cleaning, exploratory analysis, statistical modeling, visualization, testing, and documentation. An `ai-documentation.txt` is included as a part of documenting our workflow.

### Project Structure

    final-project-2-team-4/
    ├── data/
    │   ├── arrests_codebook.md 
    │   ├── arrests.csv
    │   ├── calls_for_service_codebook.md
    │   ├── calls_for_service.csv
    │   ├── use_of_force_codebook.md
    │   └── use_of_force.csv
    │
    ├── scripts/
    │   ├── analysis_utils/
    │   ├── arrest_charges/
    │   ├── assumption_plots/
    │   ├── helper_code/ 
    │   ├── arrest-severity_analysis.ipynb
    │   ├── arrest-severity_EDA.py
    │   ├── calls-and-geography_analysis.ipynb
    │   ├── daylight.py
    │   ├── force-and-arrest-types_analysis.ipynb
    │   ├── main_analysis.ipynb
    │   ├── multiple-arrests_analysis.ipynb
    │   ├── officer-call-type_analysis.ipynb
    │   ├── officer-call-type_EDA.py
    │   └── ...
    │
    ├── outputs/
    │   └── generated figures, tables, and analysis results
    │
    ├── tests/
    │   └── automated tests for project functions
    │
    ├── .gitignore
    ├── ai-documentation.txt
    ├── contributions.md
    ├── environment.yml
    ├── instructions.md
    ├── LICENSE
    ├── Makefile
    ├── myst.yml
    └── README.md 


The `data/` directory contains the datasets used for the project's analyses, with data downloaded via `scripts/helper_code/`. The `scripts/` directory contains the main analysis notebooks, exploratory data analysis scripts, and supporting scripts for statistical diagnostics, as well as scripts for functions. The `assumption_plots/` contains functions used to evaluate regression assumptions, while `arrest_charges/` and `daylight.py` contain functions to parse arrest charges and classify events by daylight.

The `outputs/` directory contains figures, tables, and other results generated by the analyses. The `tests/` directory contains automated tests for the reusable functions used throughout the project. The `Makefile` connects these components into a reproducible workflow, allowing users to create the environment, run the analyses, execute the tests, and clean generated outputs.

---

## Outputs

The `outputs/` directory includes all figures, tables, and other statistical results generated by the analyses. Additionally, to run all analyses, use the following commands:

    make analysis

### Myst Website

The project's analyses are available to view at the following MyST website:

[https://ucb-stat159-f26.github.io/final-project-2-team-4/](https://ucb-stat159-f26.github.io/final-project-2-team-4/)

The project was configured in `myst.yml`, including the page order and the MyST theme. GitHub Pages were set up to use GitHub Actions.