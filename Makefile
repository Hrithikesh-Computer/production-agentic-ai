UV ?= uv
PYTHON ?= uv run --no-project --no-sync python

.PHONY: setup test lint audit eval demo evidence

setup:
	$(UV) venv --allow-existing
	$(UV) pip install --require-hashes -r requirements-dev.lock

test:
	$(PYTHON) -m pytest -q

lint:
	$(PYTHON) -m ruff check .

audit:
	$(PYTHON) -m pip_audit

eval:
	$(PYTHON) scripts/check_crm_validation_evidence.py

demo:
	$(PYTHON) 04-reference-implementation/adaptive-response-filter/demo.py

evidence:
	$(PYTHON) scripts/update_evidence.py
