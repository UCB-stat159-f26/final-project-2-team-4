# Makefile
#
# Usage:
#   make env    create or update the conda environment
#   make all    run all notebooks and build the final PDF
#   make test   run the tests for the functions
#   make clean  remove generated outputs (PDF)
#

ENV_FILE = environment.yml
CODE_DIR = scripts
OUT_DIR = outputs

MAIN_NB = $(CODE_DIR)/main_analysis.ipynb

# Execute a notebook and save the results in the same file
RUN_NB = jupyter nbconvert --to notebook --execute --inplace

.PHONY: all env test clean analysis main pdf \
	multiple-arrests race-profiling priority-progress officer-call-type arrest-severity member2-analysis

# all goes first so it is the default target
all: analysis main pdf

# ---- Environment ----
env:
	conda env create -f $(ENV_FILE) || conda env update -f $(ENV_FILE) --prune

# ---- Analysis notebooks (they run before the main analysis) ----
analysis: multiple-arrests race-profiling priority-progress officer-call-type arrest-severity member2-analysis

# Maria Jose
multiple-arrests: $(CODE_DIR)/multiple-arrests_analysis.ipynb $(CODE_DIR)/arrest_charges/charges.py
	$(RUN_NB) $<

race-profiling: $(CODE_DIR)/race-profiling_analysis.ipynb $(CODE_DIR)/daylight.py
	$(RUN_NB) $<

# Talia Nguyen: 
priority-progress: $(CODE_DIR)/priority-progress_analysis.ipynb \
    $(CODE_DIR)/assumption_plots/assumption_plot_1.py \
    $(CODE_DIR)/assumption_plots/assumption_plot_2.py \
    $(CODE_DIR)/assumption_plots/assumption_plot_3.py \
    $(CODE_DIR)/assumption_plots/assumption_plot_4.py \
    $(CODE_DIR)/priority-progress_EDA.py
	python $(CODE_DIR)/priority-progress_EDA.py
	$(RUN_NB) $(CODE_DIR)/priority-progress_analysis.ipynb

officer-call-type: $(CODE_DIR)/officer-call-type_analysis.ipynb \
    $(CODE_DIR)/officer-call-type_EDA.py
	python $(CODE_DIR)/officer-call-type_EDA.py
	$(RUN_NB) $(CODE_DIR)/officer-call-type_analysis.ipynb

arrest-severity: $(CODE_DIR)/arrest-severity_analysis.ipynb \
    $(CODE_DIR)/arrest-severity_EDA.py
	python $(CODE_DIR)/arrest-severity_EDA.py
	$(RUN_NB) $(CODE_DIR)/arrest-severity_analysis.ipynb

# TODO (member 2): replace with your notebook and helper .py file
member2-analysis: $(CODE_DIR)/MEMBER2_analysis.ipynb
	$(RUN_NB) $<

# ---- Main analysis  ----
main: analysis
	$(RUN_NB) $(MAIN_NB)

# TODO: confirm how the PDF will be built (nbconvert needs LaTeX installed)
pdf: main
	jupyter nbconvert --to pdf --output-dir $(OUT_DIR) $(MAIN_NB)

# ---- Tests ----
test:
	PYTHONPATH=$(CODE_DIR) python -m pytest tests/

# ---- Clean ----
clean:
	rm -f $(OUT_DIR)/*.pdf