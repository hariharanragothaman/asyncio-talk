"""
A producer-consumer pipeline with backpressure using asyncio.Queue.
"""
import asyncio
import random
from dataclasses import dataclass
from typing import Optional

@dataclass
class Record:
    id: int
    url: str
    payload: Optional[dict] = None

async def producer(q: asyncio.Queue, n: int = 30) -> None:
    for i in range(n):
        url = f"https://httpbin.org/delay/{random.uniform(0.05,0.25):.2f}"
        await q.put(Record(id=i, url=url))
    # signal consumers to stop
    for _ in range(3):
        await q.put(None)  # type: ignore

async def consumer(name: str, q: asyncio.Queue) -> None:
    import httpx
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
    q: asyncio.Queue = asyncio.Queue(maxsize=50)
    prod = asyncio.create_task(producer(q, n=40))
    consumers = [asyncio.create_task(consumer(f"C{i}", q)) for i in range(3)]
    await prod
    await q.join()  # wait until all tasks are processed
    # stop consumers
    for _ in consumers:
        await q.put(None)
    await asyncio.gather(*consumers)

if __name__ == "__main__":
    asyncio.run(main())
