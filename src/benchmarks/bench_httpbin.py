import argparse
import asyncio
import time
import httpx

async def run_once(concurrency: int, requests: int, delay: float) -> float:
    url = f"https://httpbin.org/delay/{delay}"
    limits = httpx.Limits(max_keepalive_connections=concurrency, max_connections=concurrency)
    async with httpx.AsyncClient(limits=limits) as client:
        async def one():
            start = time.perf_counter()
            r = await client.get(url, timeout=10.0)
            r.raise_for_status()
            return time.perf_counter() - start
        sem = asyncio.Semaphore(concurrency)
        async def worker():
            async with sem:
                return await one()
        latencies = await asyncio.gather(*[worker() for _ in range(requests)])
        return sum(latencies)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--concurrency", type=int, default=20)
    ap.add_argument("--requests", type=int, default=50)
    ap.add_argument("--delay", type=float, default=0.2)
    args = ap.parse_args()

    total = asyncio.run(run_once(args.concurrency, args.requests, args.delay))
    rps = args.requests / total if total > 0 else 0
    print(f"total time of all requests (sum of per-request latency): {total:.2f}s")
    print(f"approx throughput (requests/second): {rps:.2f}")

if __name__ == "__main__":
    main()
