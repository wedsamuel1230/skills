.PHONY: verify eval install payload sync

verify:
	./scripts/verify.sh

eval:
	./scripts/eval-skills.sh

install:
	./install.sh --target omp

payload:
	./install.sh --target omp --payload .

sync:
	python3 scripts/sync-skills.py
