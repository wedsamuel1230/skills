.PHONY: verify eval install payload sync

verify:
	./scripts/verify.sh

eval:
	./scripts/eval-skills.sh
	./evals/eval-pcb-numbers.sh

eval-pcb:
	./evals/eval-pcb-numbers.sh

install:
	./install.sh --target omp

payload:
	./install.sh --target omp --payload .

sync:
	python3 scripts/sync-skills.py
