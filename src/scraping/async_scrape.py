import argparse
import asyncio
from typing import List
import httpx
from bs4 import BeautifulSoup

async def fetch_html(client: httpx.AsyncClient, url: str) -> str:
    r = await client.get(url, timeout=15.0)
    r.raise_for_status()
    return r.text

def extract_title(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")
    if soup.title and soup.title.string:
        return soup.title.string.strip()
    h1 = soup.find("h1")
    return h1.get_text(strip=True) if h1 else "(no title)"

async def main(urls: List[str]):
    async with httpx.AsyncClient() as client:
        htmls = await asyncio.gather(*(fetch_html(client, u) for u in urls))
        for u, html in zip(urls, htmls):
            print(u, "→", extract_title(html))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--urls", nargs="+", required=True)
    args = ap.parse_args()
    asyncio.run(main(args.urls))
