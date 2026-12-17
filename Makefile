.PHONY: help install data train project report test lint format clean

PYTHON ?= python

help:
	@echo "Refugia pipeline targets:"
	@echo "  make install  - Install package with dev dependencies"
	@echo "  make data     - Fetch GBIF, clean occurrences, prepare climate, build dataset"
	@echo "  make train    - Train and spatially validate SDMs"
	@echo "  make project  - Project future suitability and compute refugia"
	@echo "  make report   - Generate summary maps and tables"
	@echo "  make test     - Run unit tests"
	@echo "  make lint     - Run ruff linter"
	@echo "  make format   - Format code with ruff"

install:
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

report:
	$(PYTHON) scripts/08_make_report.py

test:
	$(PYTHON) -m pytest

lint:
	ruff check src scripts tests app

format:
	ruff format src scripts tests app
