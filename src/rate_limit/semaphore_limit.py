import asyncio
import random
from collections.abc import Iterable

import httpx

CONCURRENCY = 10
URLS = [f"https://httpbin.org/delay/{random.uniform(0.1, 0.5):.2f}" for _ in range(50)]


async def bounded_fetch(sem: asyncio.Semaphore, client: httpx.AsyncClient, url: str) -> tuple[str, int]:
    async with sem:
        r = await client.get(url, timeout=10.0)
        return url, r.status_code


async def run(urls: Iterable[str], concurrency: int = CONCURRENCY):
    sem = asyncio.Semaphore(concurrency)
    limits = httpx.Limits(max_connections=concurrency, max_keepalive_connections=concurrency)
    async with httpx.AsyncClient(limits=limits) as client:
        tasks = [asyncio.create_task(bounded_fetch(sem, client, u)) for u in urls]
        results = []
        for future in asyncio.as_completed(tasks):
            results.append(await future)
            print(f"done: {len(results)}/{len(tasks)}")
        return results


if __name__ == "__main__":
    asyncio.run(run(URLS))
