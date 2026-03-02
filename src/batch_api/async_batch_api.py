import asyncio
from typing import Any

import httpx

API = "https://jsonplaceholder.typicode.com/posts/{id}"


async def get_post(client: httpx.AsyncClient, pid: int) -> dict[str, Any]:
    url = API.format(id=pid)
    r = await client.get(url, timeout=10.0)
    r.raise_for_status()
    return r.json()


async def batch_get(ids: list[int], concurrency: int = 20) -> list[dict[str, Any]]:
    sem = asyncio.Semaphore(concurrency)
    limits = httpx.Limits(max_connections=concurrency, max_keepalive_connections=concurrency)
    async with httpx.AsyncClient(limits=limits) as client:
        async def worker(i: int):
            async with sem:
                for attempt in range(3):
                    try:
                        return await get_post(client, i)
                    except httpx.HTTPError:
                        await asyncio.sleep(0.2 * (attempt + 1))
                raise RuntimeError(f"Failed after retries: {i}")
        results = await asyncio.gather(*(worker(i) for i in ids))
    return results


async def main():
    ids = list(range(1, 51))
    data = await batch_get(ids, concurrency=25)
    print(f"fetched: {len(data)} posts; sample title: {data[0]['title'][:60]}...")


if __name__ == "__main__":
    asyncio.run(main())
