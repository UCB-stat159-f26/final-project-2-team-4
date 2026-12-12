# Contributions and Reflections

## Contributions

### María José Abascal Miguel

- Research question 1 (multiple arrests): analysis notebook `scripts/multiple-arrests_analysis.ipynb`, comparing people arrested once and multiple times by demographics and charges, using Crime Data (Arrests).
- Research question 2 (race profiling): analysis notebook `scripts/race-profiling_analysis.ipynb`, classifying arrests and calls for service as daylight or dark with sun times for Berkeley, plus a supplementary comparison with Use of Force data.
- Functions and tests: `split_charges` and `classify_charge_level` (`scripts/arrest_charges/charges.py`), and `get_sun_times` and `classify_light` (`scripts/daylight.py`), with their tests in `tests/`.
- Makefile: created the structure (`env`, `all`, `test`, `clean`) and opened issues for team members to add their analyses.
- LICENSE: added the MIT License and the licensing section.
- Website: contributed to the MyST site with the rest of the team.

### Talia Nguyen

- Downloading data: Downloaded and organized the BPD datasets used throughout the project using scripts located in `scripts/helper_code/`. Each data set has its own downloading script
- Research question 1 (arrest severity): analysis notebook `scripts/arrest-severity_analysis.ipynb` and EDA python script `scripts/arrest-severity_EDA.py`, examining whether the relationship between race and arrest severity changed over time using arrest status and use-of-form measures from `use_of_force.csv`
- Research question 2 (officer call type): analysis notebook `scripts/officer-call-type_analysis.ipynb` and EDA python script `scripts/officer-call-type_EDA.py`, looking at the relationship between officer-initiated calls and call type using `calls_for_service.csv`
- Research question 3 (priority progress): analysis notebook `scripts/priority-progress_analysis.ipynb` and EDA python script `scripts/priority-progress_EDA.py`, seeing if there is a relationship between call priority and report progress status using `calls_for_service.csv`, including linear regression models and diagnostic assumption plots
- Functions and tests: created and tested reusable analysis and data-processing scripts including regression diagnostic scripts for the assumptions of linearity located in `scripts/assumption_plots/`, with corresponding tests in the `tests/` directory
- `environment.yml`: created and configured the Conda environment with the Python dependencies required to run the project's analyses and tests
- Binder + badge: set up Binder configuration and added a Binder launch badge to the `README.md` so the project can be run interactively without requiring a local installation
- Website: contributed to deploying the MyST site 
- `README.md`: added documentation describing project workflow, project structure, reproducibility, and project background


## Reflections

### María José Abascal Miguel
I think when I created the questions I should have done a previous basic analysis of each of the data sets. This is because once I started making the notebooks I saw that there where a bunch of limitations that my questions presented based on the databases we had access to.
Beginning with my first question: Who are the people arrested multiple times by BPD between October 31 and November 25, 2026, and how do their charges compare with those of people arrested only once?
- I actually had to change the date range because of the data available; previously the question was between October 8 and November 5.
- Also right away even before starting the notebook I realized there weren't many arrests during the range of the data set. It did not cover much time.
- I also realized there was a possibility that there weren't any repeat offenders. In the end there where.
- Also some of the analysis could be skewed because of the possibility of misspelling and mismatching of people being arrested.
For my second question: Is there more racial profiling occurring at night? Are there correlations between demographics and time of day that certain police interactions occur? I found ever more limitations by not doing a previous basic analysis.
- The arrests cover less than one month (176 arrests), so race-by-light comparisons rely on small counts and are descriptive.
- Arrests are an outcome of police contact, not stops.The results cannot be read as a formal test of profiling of the cops because many of the arrests where an outcome of people contacting the police instead of the other way around.
- Lack of data:
- Calls for Service has no race information; so I had to change the analysis only to describe when officer-initiated activity happens.
- Use of force has no information on the time of the event, so I ended up using it only for a supplementary analysis.
And finally reflecting about reproducibility in this project it has been very useful to use many of the things we where taught during the class. I used branches for both of my questions, for the notebooks, tests, functions and outputs. This really helped me to not have any issues with my other team members and had my own time to finish all my analysis.
Also, I used issues to point to where I still had work to do and where my team members also had things to do. To not lose any of the pending tasks. 


### Talia Nguyen

As a Statistics major that hasn't really done a lot of data science work like this class before, I found it interesting in the final project that I had more difficulties with the repository than with the actual analyses. Updating data from this kind of source was something I had to learn in this class (mainly in Project 2).

I quite enjoyed doing the statistical analyses once the data was uploaded, and in creating the new functions to replace the ones I would've used in R (the assumption plots for OLS modeling), it was cool to see how the function in R was potentially build. I didn't have too many difficulties in cleaning the data, considering the questions I was answering.

From the analyses:

- In `priority-progress` and `officer-call-type`, it was interesting how I had to figure out what the columns meant, and the original questions that I had asked weren't what I initially thought I was going to answer. For example, with `priority-progress`, I thought I was going to be answering of if there was a correlation between the priority of the event being called about and the progress of the call's event, rather than the latter being whether the event was in progress or not. I was still curious about the results, but it was not what I had initially intended.
- For `officer-call-type`, there were so many different call types, and it didn't feel proper for me to group them together, as that is a biased point of view.
- I found it interesting for `arrest-severity` that one's race x level of force vs year were not correlated. I feel that nowadays, so many events are so charged and I feel like there could be harmful interpretations of these statistics in politics.

In terms of other aspects of the project, learning how to create a binder link and badge was pretty cool to see, especially with how it takes you to the working repository. Additionally, creating the MyST website took a bit of trouble shooting, especially to have a working public link. However, it was very cool to see how this program takes notebooks and compiles them into a website.

Thanks for a great semester!