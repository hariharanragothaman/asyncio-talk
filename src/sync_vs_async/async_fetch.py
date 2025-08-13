import asyncio
import httpx
from src.utils.timer import timer

URLS = [f"https://httpbin.org/delay/0.2" for _ in range(20)]

async def fetch(client: httpx.AsyncClient, url: str) -> int:
    r = await client.get(url, timeout=10.0)
    return r.status_code

async def main():
    limits = httpx.Limits(max_keepalive_connections=20, max_connections=20)
    async with httpx.AsyncClient(limits=limits) as client:
        with timer("async total"):
            tasks = [asyncio.create_task(fetch(client, u)) for u in URLS]
            statuses = await asyncio.gather(*tasks)
            print(f"async: fetched {len(statuses)} URLs")

if __name__ == "__main__":
    asyncio.run(main())
