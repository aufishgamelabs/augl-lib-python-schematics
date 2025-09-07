PY := .venv/bin/python
PY_VER := 3.13
PY_DIRS := src

deps: .venv py-deps
	@echo "Depencies installed..."

lint: py-lint
	@echo "Lint checks complete..."

py-deps:
	@echo "Installing python dependencies..."
	@[ -d .venv ] || $(PY_VER) -m venv .venv
	@$(PY) -m pip install --upgrade pip
	@$(PY) -m pip install -r requirements-dev.txt

py-lint:
	@echo "Running python lint checks..."
	@echo "Sorting imports..."
	@$(PY) -m isort --line-length 88 $(PY_DIRS)
	@echo "Formatting code..."
	@$(PY) -m black --line-length 88 $(PY_DIRS)
	@echo "Type checking..."
	@$(PY) -m mypy $(PY_DIRS)
	@echo "Linting code..."
	@$(PY) -m pylint $(PY_DIRS)
	@echo "Checking spelling..."
	@$(PY) -m codespell --ignore-words-list=aug,augl

.venv:
	@echo "Creating virtual environment..."
	@python$(PY_VER) -m venv .venv
	@echo "Virtual environment created."
	@echo source .venv/bin/activate