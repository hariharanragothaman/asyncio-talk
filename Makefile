.PHONY: install test lint bench clean

install:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

test:
	PYTHONPATH=. pytest -q

lint:
	ruff check src/ tests/

bench:
	PYTHONPATH=. python src/benchmarks/bench_httpbin.py --concurrency 50 --requests 200 --delay 0.2

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .ruff_cache downloads/
