PYTHON ?= python3

.PHONY: verify verify-all eval eval-pcb outcomes install payload sync

verify:
	$(PYTHON) scripts/verify.py

verify-all: verify

eval:
	$(PYTHON) scripts/eval_skills.py --static
	./evals/eval-pcb-numbers.sh

eval-pcb:
	./evals/eval-pcb-numbers.sh

outcomes:
	$(PYTHON) scripts/eval_skills.py --outcome

install:
	$(PYTHON) install.py --target omp

payload:
	$(PYTHON) install.py --target omp --payload .

sync:
	$(PYTHON) scripts/sync-skills.py
