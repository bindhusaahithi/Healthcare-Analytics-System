PYTHON ?= python3

.PHONY: bootstrap generate etl export run-flask run-streamlit test

bootstrap:
	$(PYTHON) -m venv .venv
	. .venv/bin/activate && pip install -r requirements.txt && pip install -r requirements-dev.txt

generate:
	$(PYTHON) scripts/generate_sample_data.py

etl:
	$(PYTHON) scripts/run_etl.py

export:
	$(PYTHON) scripts/export_power_bi_dataset.py

run-flask:
	$(PYTHON) app.py

run-streamlit:
	streamlit run streamlit_app.py

test:
	pytest
