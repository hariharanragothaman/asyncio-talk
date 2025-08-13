# Async Python for Data Science: Speeding Up IO‑Bound Workflows

This repository accompanies the talk **"Async Python for Data Science: Speeding Up IO‑Bound Workflows."**
It contains runnable examples, benchmarks, and a slide deck (Markdown) showing how `asyncio` plus libraries
like `httpx` and `aiofiles` can transform I/O-heavy data tasks (scraping, batch APIs, ingestion pipelines).

## Quick Start

```bash
# (Recommended) create & activate a virtual environment
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt

# Try a simple demo hitting httpbin with delays (internet required)
python src/sync_vs_async/sync_fetch.py
python src/sync_vs_async/async_fetch.py

# Run the small benchmark harness
python src/benchmarks/bench_httpbin.py --concurrency 20 --requests 50 --delay 0.2

# Scrape sample pages (uses bs4 for parsing)
python src/scraping/async_scrape.py --urls https://example.com https://httpbin.org/html

# Run tests
pytest -q
```

> **Note:** The examples use public demo endpoints like `https://httpbin.org/` and `https://jsonplaceholder.typicode.com/`.
These services are for demonstration and may be rate-limited. Adjust concurrency with flags as needed.

## Repository Layout

- `slides/slides.md` – speaker-ready slide deck (Markdown, works nicely with Marp or Deckset)
- `src/` – code examples
  - `sync_vs_async/` – side-by-side sequential vs async HTTP fetching
  - `models/` – compare threads vs asyncio for I/O
  - `rate_limit/` – backpressure with semaphores and client-side limits
  - `io/` – async file I/O with `aiofiles`
  - `scraping/` – async scraping with parsing
  - `batch_api/` – batching & retries for API workloads
  - `structuring/` – pipeline pattern with `asyncio.Queue`
  - `benchmarks/` – lightweight benchmark harness against httpbin
  - `utils/` – small helpers (timers, retry wrappers)
- `tests/` – minimal `pytest`/`pytest-asyncio` examples

## Talk Outline (see `slides/slides.md` for full details)

1. Why Async for Data Workflows?
2. Asyncio Crash Course (awaitables, tasks, scheduling)
3. HTTP at Scale with `httpx` (gather, limits, retries)
4. Backpressure & Rate Limiting
5. Async File I/O with `aiofiles`
6. Web Scraping: async fetching + parsing
7. Structuring a Production-Ready Pipeline (Queues, cancellation, timeouts)
8. Threads vs Async for I/O
9. Benchmarking the Delta
10. Testing & Gotchas

## License

MIT
