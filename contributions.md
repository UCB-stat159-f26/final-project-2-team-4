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

### Maggie Dong

- Research question 1 (use of force and arrest status). I wrote scripts/force-and-arrest-types_analysis.ipynb to compare arrest shares by maximum force level and by the ten most common force types. I checked whether the Use of Force and Arrests files could be linked, cleaned the force records, and grouped them by subject and incident. I fit a logistic regression with incident-clustered standard errors and summarized the arrest categories separately.
- Research question 2 (calls for service by ZIP code). I wrote scripts/calls-and-geography_analysis.ipynb to compare the mix of recorded call types across Berkeley ZIP codes. I checked how many calls were available in each ZIP, calculated the percentage in each call category, and created a heatmap and summary tables.
- Reusable code. I used the shared row_percentages function in scripts/analysis_utils/percentages.py in both notebooks to calculate percentages within each force category or ZIP code.
- Makefile. I added targets for both notebooks and verified that they ran from DataHub and regenerated their outputs.
- Main report and website. I added the research questions, assumptions, figures, and findings for both analyses to scripts/main_analysis.ipynb. I added both notebooks to the MyST sidebar and checked that they were included in the site build.
- Codebook. I prepared data/use_of_force_codebook.md, including how to interpret the incident and subject identifiers, force levels and types, and arrest status.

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

### Maggie Dong

The biggest thing I learned was to look at what the data can actually answer before settling on a question. I originally wanted to see whether certain types of force were associated with specific types of arrests. Early on, I found that the Use of Force and Arrests files had no exact matches on their incident identifiers, and there were only 12 unique use-of-force incidents in the period the files shared. The Use of Force file already recorded whether each subject was arrested, which gave me a way to ask a related question using one dataset.

I also had to think about what each row represented. At first it was easy to read a force record as one encounter, but the same subject could show up multiple times in one incident. I used the highest force level for each subject and incident when comparing severity. For the force-type analysis, I counted each subject once per type within an incident, since more than one type of force could have been used. Working through those choices helped me see how much the denominator matters when reporting something as simple as an arrest percentage.

For the calls-for-service analysis, I was worried that most of the records would fall in a single ZIP code and there wouldn’t be much to compare. The counts showed that nine ZIP codes had thousands of calls each. A few others had much smaller counts, which made some percentages look striking even though they represented very few calls. That was a good reminder to look at the counts alongside the percentages before deciding what to highlight.

I also got more comfortable with how the notebooks, Makefile, and website fit together. I was surprised to see Git flag several notebooks as modified after make all, even though I hadn’t edited their code. I learned that rerunning notebooks in place updates their saved outputs, and that keeping figures in outputs/ lets the main report display them without repeating the analysis. Next time, I’d check record linkage and group sizes earlier and test how each notebook fits into the shared build as I go.

Thank you for a great semester!