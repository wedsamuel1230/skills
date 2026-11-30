.PHONY: verify eval install payload

verify:
	./scripts/verify.sh

eval:
	./scripts/eval-skills.sh

install:
	./install.sh --target omp

payload:
	./install.sh --target omp --payload .
