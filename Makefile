PYTHON ?= python3
export PYTHONDONTWRITEBYTECODE = 1
.PHONY: board check work data test proofs verify scope

board:
	$(PYTHON) tools/work.py board

work:
	$(PYTHON) tools/work.py check

data:
	$(PYTHON) tools/verify.py data

test:
	$(PYTHON) -m unittest discover -s tests -v

check: work data test

proofs:
	$(PYTHON) tools/verify.py proofs

verify: check proofs

scope:
	@test -n "$(BASE)" || (echo 'Supply BASE, for example make scope BASE=origin/main'; exit 2)
	$(PYTHON) tools/work.py check --base "$(BASE)"
