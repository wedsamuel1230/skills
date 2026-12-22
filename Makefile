PYTHON ?= python3

.PHONY: verify verify-all eval outcomes install payload sync

verify:
	$(PYTHON) scripts/verify.py

verify-all: verify

eval:
	$(PYTHON) scripts/eval_skills.py --static

outcomes:
	$(PYTHON) scripts/eval_skills.py --outcome

install:
	$(PYTHON) install.py --target omp

payload:
	$(PYTHON) install.py --target omp --payload .

sync:
	$(PYTHON) scripts/sync-skills.py
