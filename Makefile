.PHONY: install test bench

install:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

test:
	pytest -q

bench:
	python src/benchmarks/bench_httpbin.py --concurrency 50 --requests 200 --delay 0.2
