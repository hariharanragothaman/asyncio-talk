import asyncio

import aiofiles
import httpx
from pathlib import Path

OUT = Path("downloads")

URLS = [
    "https://httpbin.org/bytes/10240",
    "https://httpbin.org/bytes/20480",
    "https://httpbin.org/bytes/51200",
]


async def download_to_file(client: httpx.AsyncClient, url: str, dest: Path):
    resp = await client.get(url, timeout=20.0)
    resp.raise_for_status()
    async with aiofiles.open(dest, "wb") as f:
        await f.write(resp.content)
    print(f"saved {dest}")


async def main():
    OUT.mkdir(exist_ok=True, parents=True)
    async with httpx.AsyncClient() as client:
        tasks = []
        for i, url in enumerate(URLS, 1):
            dest = OUT / f"file_{i}.bin"
            tasks.append(asyncio.create_task(download_to_file(client, url, dest)))
        await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
