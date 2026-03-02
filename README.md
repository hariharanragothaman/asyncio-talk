<p align="center">
  <h1 align="center">asyncio-talk</h1>
</p>

<p align="center">
  <em>Async Python for Data Science — Speeding Up IO‑Bound Workflows</em>
</p>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white" alt="Python 3.10+"></a>
  <a href="https://github.com/hariharanragothaman/asyncio-talk/actions/workflows/ci.yml"><img src="https://github.com/hariharanragothaman/asyncio-talk/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#how-it-works">How It Works</a> •
  <a href="#quick-start">Quick Start</a> •
  <a href="#examples">Examples</a> •
  <a href="#testing">Testing</a> •
  <a href="#project-layout">Project Layout</a> •
  <a href="#talk-outline">Talk Outline</a>
</p>

---

## Features

- **Sync vs Async** — side-by-side comparison of sequential and concurrent HTTP fetching
- **Rate Limiting** — backpressure with `asyncio.Semaphore` and `httpx` connection limits
- **Async File I/O** — non-blocking downloads with `aiofiles`
- **Web Scraping** — concurrent fetching + HTML parsing with BeautifulSoup
- **Batch APIs** — fan-out API calls with retries and exponential backoff
- **Pipelines** — producer–consumer patterns using `asyncio.Queue` with backpressure
- **Threads vs Async** — compare `ThreadPoolExecutor` against native asyncio for I/O
- **Benchmarking** — lightweight harness measuring wall-clock time, throughput, and latency percentiles

## How It Works

```mermaid
graph LR
    A[URLs / API IDs] --> B[asyncio Event Loop]
    B --> C[httpx.AsyncClient]
    C --> D[Semaphore Rate Limit]
    D --> E[Concurrent Requests]
    E --> F[Process / Parse / Store]
    F --> G[Results]
```

The examples demonstrate how Python's `asyncio` event loop multiplexes I/O-bound work — HTTP calls, file writes, and scraping — across a single thread, achieving concurrency without the overhead of OS threads.

## Quick Start

```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Run a quick side-by-side demo (internet required):

```bash
PYTHONPATH=. python src/sync_vs_async/sync_fetch.py
PYTHONPATH=. python src/sync_vs_async/async_fetch.py
```

Run tests:

```bash
make test
```

## Examples

| Example | Command |
|---|---|
| Sync vs Async fetch | `PYTHONPATH=. python src/sync_vs_async/sync_fetch.py` |
| Async fetch (20 URLs) | `PYTHONPATH=. python src/sync_vs_async/async_fetch.py` |
| Threading comparison | `PYTHONPATH=. python src/models/threading_vs_asyncio/threading_fetch.py` |
| Semaphore rate limiting | `PYTHONPATH=. python src/rate_limit/semaphore_limit.py` |
| Async file downloads | `PYTHONPATH=. python src/io/async_file_io.py` |
| Async web scraping | `PYTHONPATH=. python src/scraping/async_scrape.py --urls https://example.com` |
| Batch API with retries | `PYTHONPATH=. python src/batch_api/async_batch_api.py` |
| Producer–consumer pipeline | `PYTHONPATH=. python src/structuring/pipeline.py` |
| Benchmark harness | `PYTHONPATH=. python src/benchmarks/bench_httpbin.py --concurrency 20 --requests 50 --delay 0.2` |

> **Note:** Examples use public endpoints (`httpbin.org`, `jsonplaceholder.typicode.com`) that may be rate-limited. Adjust concurrency flags as needed.

## Testing

```bash
make test          # run all tests
make lint          # lint with ruff
make bench         # run benchmark harness
```

Tests use `pytest` with `pytest-asyncio` for async test support.

## Project Layout

```
asyncio-talk/
├── src/
│   ├── sync_vs_async/          # Side-by-side sync vs async HTTP fetching
│   │   ├── sync_fetch.py
│   │   ├── async_fetch.py
│   │   ├── example1.py
│   │   └── example1_asyncio.py
│   ├── models/                 # Threading vs asyncio comparison
│   │   └── threading_vs_asyncio/
│   │       └── threading_fetch.py
│   ├── rate_limit/             # Backpressure with semaphores
│   │   └── semaphore_limit.py
│   ├── io/                     # Async file I/O with aiofiles
│   │   └── async_file_io.py
│   ├── scraping/               # Async scraping + parsing
│   │   └── async_scrape.py
│   ├── batch_api/              # Batch API calls with retries
│   │   ├── async_batch_api.py
│   │   ├── chained.py
│   │   └── queue_integration.py
│   ├── patterns/               # Coroutine patterns (chaining, queues)
│   │   ├── coroutine_chaining.py
│   │   └── coroutine_queue.py
│   ├── structuring/            # Production-ready pipeline
│   │   └── pipeline.py
│   ├── benchmarks/             # Benchmark harness
│   │   └── bench_httpbin.py
│   └── utils/                  # Helpers (timer)
│       └── timer.py
├── tests/                      # pytest + pytest-asyncio tests
│   ├── test_timer.py
│   ├── test_async_example.py
│   ├── test_scraping.py
│   └── test_batch_api.py
├── slides/
│   └── slides.md               # Marp-ready slide deck
├── .github/
│   └── workflows/
│       └── ci.yml              # CI: lint + test
├── Makefile
├── requirements.txt
├── LICENSE                     # MIT
└── README.md
```

## Talk Outline

> See `slides/slides.md` for the full speaker-ready deck (Marp / Deckset compatible).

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

[MIT](LICENSE)
