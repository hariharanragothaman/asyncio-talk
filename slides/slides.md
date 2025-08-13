---
title: Async Python for Data Science
paginate: true
marp: true
---

# Async Python for Data Science
### Speeding Up IO‑Bound Workflows

- Most DS scripts are sync + blocking I/O
- `asyncio` + `httpx` + `aiofiles` = massive latency hiding
- Real examples: scraping, batch APIs, ingestion

---

## 1) When to use Async?

- Your tasks *wait* (network, disk, subprocesses) more than they *compute*
- High fan-out I/O (hundreds/thousands of small requests)
- **Not** for heavy CPU (use processes/native extensions)

---

## 2) `asyncio` crash course

- `async def` defines a coroutine (awaitable)
- `await` yields control while waiting
- `asyncio.create_task()` schedules work concurrently
- `asyncio.gather()` vs `as_completed()`
- Cancellation & timeouts

_Code: `src/sync_vs_async/async_fetch.py`_

---

## 3) HTTP at scale with `httpx`

- One `AsyncClient` per service; reuse connections
- Tune `Limits`, timeouts, and retries
- Batching with `gather()`; cap concurrency

_Code: `src/batch_api/async_batch_api.py`_

---

## 4) Backpressure & rate limiting

- `asyncio.Semaphore` to cap in-flight work
- Queue size as a natural throttle
- Avoid DOSing upstream

_Code: `src/rate_limit/semaphore_limit.py`_

---

## 5) Async file I/O with `aiofiles`

- Stream to disk while requests are inflight
- Keep event loop responsive

_Code: `src/io/async_file_io.py`_

---

## 6) Web scraping

- Async fetch HTML → parse → extract
- Handle robots / polite delays / retries

_Code: `src/scraping/async_scrape.py`_

---

## 7) Structuring pipelines

- Producer → Queue → Consumers
- Cancellable tasks; graceful shutdown
- Timeouts, jitter, and retries

_Code: `src/structuring/pipeline.py`_

---

## 8) Threads vs Async (I/O)

- Threads can help I/O too (GIL releases on I/O)
- Async often uses less memory and has simpler throttling
- Real-world rule: measure!

_Code: `src/models/threading_vs_asyncio/*`_

---

## 9) Benchmarks

- Use predictable endpoints (httpbin delay)
- Vary N, concurrency, delay
- Plot: throughput & latency

_Code: `src/benchmarks/bench_httpbin.py`_

---

## 10) Testing & gotchas

- `pytest-asyncio` for coroutine tests
- Avoid un-awaited coroutines
- Always bound concurrency
- Close clients, handle cancellations

---

## Links & Repo

- Slides + code in the repo
- MIT licensed
