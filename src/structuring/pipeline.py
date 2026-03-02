"""
A producer-consumer pipeline with backpressure using asyncio.Queue.
"""
import asyncio
import random
from dataclasses import dataclass

import httpx


@dataclass
class Record:
    id: int
    url: str
    payload: dict | None = None


async def producer(q: asyncio.Queue, n: int = 30, num_consumers: int = 3) -> None:
    for i in range(n):
        url = f"https://httpbin.org/delay/{random.uniform(0.05, 0.25):.2f}"
        await q.put(Record(id=i, url=url))
    for _ in range(num_consumers):
        await q.put(None)  # type: ignore[arg-type]


async def consumer(name: str, q: asyncio.Queue) -> None:
    async with httpx.AsyncClient() as client:
        while True:
            item = await q.get()
            if item is None:
                q.task_done()
                break
            try:
                r = await client.get(item.url, timeout=10.0)
                item.payload = {"status": r.status_code}
                print(f"{name} processed {item.id}")
            finally:
                q.task_done()


async def main():
    num_consumers = 3
    q: asyncio.Queue = asyncio.Queue(maxsize=50)
    prod = asyncio.create_task(producer(q, n=40, num_consumers=num_consumers))
    consumers = [asyncio.create_task(consumer(f"C{i}", q)) for i in range(num_consumers)]
    await prod
    await q.join()
    await asyncio.gather(*consumers)


if __name__ == "__main__":
    asyncio.run(main())
