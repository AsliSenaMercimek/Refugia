.PHONY: help setup data train project test lint

PYTHON ?= python

help:
	@echo "Refugia pipeline targets:"
	@echo "  make setup    - Install package and dev dependencies"
	@echo "  make data     - Fetch GBIF, clean occurrences, prepare climate, build dataset"
	@echo "  make train    - Train and spatially validate models"
	@echo "  make project  - Project future suitability and run refugia analysis"
	@echo "  make test     - Run pytest suite"
	@echo "  make lint     - Run ruff linter"

setup:
	$(PYTHON) -m pip install -e ".[dev]"

data:
	$(PYTHON) scripts/01_fetch_gbif.py
	$(PYTHON) scripts/02_clean_occurrences.py
	$(PYTHON) scripts/03_prepare_climate.py
	$(PYTHON) scripts/04_build_dataset.py

train:
	$(PYTHON) scripts/05_train_models.py

project:
	$(PYTHON) scripts/06_project_future.py
	$(PYTHON) scripts/07_refugia_analysis.py

test:
	$(PYTHON) -m pytest

lint:
	ruff check src scripts tests app
