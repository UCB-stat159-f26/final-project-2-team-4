## Contributions

### María José Abascal Miguel

**Contributions**
- Research question 1 (multiple arrests): analysis notebook `scripts/multiple-arrests_analysis.ipynb`, comparing people arrested once and multiple times by demographics and charges, using Crime Data (Arrests).
- Research question 2 (race profiling): analysis notebook `scripts/race-profiling_analysis.ipynb`, classifying arrests and calls for service as daylight or dark with sun times for Berkeley, plus a supplementary comparison with Use of Force data.
- Functions and tests: `split_charges` and `classify_charge_level` (`scripts/arrest_charges/charges.py`), and `get_sun_times` and `classify_light` (`scripts/daylight.py`), with their tests in `tests/`.
- Makefile: created the structure (`env`, `all`, `test`, `clean`) and opened issues for team members to add their analyses.
- LICENSE: added the MIT License and the licensing section.
- Website: contributed to the MyST site with the rest of the team.

## Reflections

### María José Abascal Miguel
I think when I created the questions I should have done a previous basic analyisis of each of the data sets. This is because once I started making the notebooks I saw that there where a bunch of limitations that my questions presented based on the databases we had access to.
Begining with my first question: Who are the people arrested multiple times by BPD between October 31 and November 25, 2026, and how do their charges compare with those of people arrested only once?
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
