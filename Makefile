# Makefile
#
# Usage:
#   make env    create or update the conda environment
#   make all    run all notebooks and build the final PDF
#   make test   run the tests for the functions
#   make clean  remove generated outputs (PDF)
#

# TODO: update with the final environment file name
ENV_FILE = WHATEVERTHENAMEIS.yml
CODE_DIR = code
HELPER_DIR = $(CODE_DIR)/helper_code
OUT_DIR = outputs

# TODO: update with the final notebook names
MAIN_NB = $(CODE_DIR)/main_analysis.ipynb

# Execute a notebook and save the results in the same file
RUN_NB = jupyter nbconvert --to notebook --execute --inplace

.PHONY: all env test clean analysis main pdf \
	multiple-arrests race-profiling member1-analysis member2-analysis

# all goes first so it is the default target
all: analysis main pdf

# ---- Environment ----
env:
	conda env create -f $(ENV_FILE) || conda env update -f $(ENV_FILE) --prune

# ---- Analysis notebooks (they run before the main analysis) ----
analysis: multiple-arrests race-profiling member1-analysis member2-analysis

# Maria Jose
multiple-arrests: $(CODE_DIR)/multiple-arrests_analysis.ipynb $(HELPER_DIR)/multiple_arrests.py
	$(RUN_NB) $<

race-profiling: $(CODE_DIR)/race-profiling_analysis.ipynb $(HELPER_DIR)/race_profiling.py
	$(RUN_NB) $<

# TODO (member 1): replace with your notebook and helper .py file
member1-analysis: $(CODE_DIR)/MEMBER1_analysis.ipynb
	$(RUN_NB) $<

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
	cd $(CODE_DIR) && python -m pytest tests/

# ---- Clean ----
clean:
	rm -f $(OUT_DIR)/*.pdf