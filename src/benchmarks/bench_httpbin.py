import argparse
import asyncio
import statistics
import time

import httpx


async def run_once(concurrency: int, num_requests: int, delay: float) -> tuple[float, list[float]]:
    url = f"https://httpbin.org/delay/{delay}"
    limits = httpx.Limits(max_keepalive_connections=concurrency, max_connections=concurrency)
    sem = asyncio.Semaphore(concurrency)

    async with httpx.AsyncClient(limits=limits) as client:
        async def worker():
            async with sem:
                start = time.perf_counter()
                r = await client.get(url, timeout=10.0)
                r.raise_for_status()
                return time.perf_counter() - start

        wall_start = time.perf_counter()
        latencies = await asyncio.gather(*[worker() for _ in range(num_requests)])
        wall_time = time.perf_counter() - wall_start

    return wall_time, list(latencies)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--concurrency", type=int, default=20)
    ap.add_argument("--requests", type=int, default=50)
    ap.add_argument("--delay", type=float, default=0.2)
    args = ap.parse_args()

    wall_time, latencies = asyncio.run(
        run_once(args.concurrency, args.requests, args.delay)
    )
    sorted_lat = sorted(latencies)
    p50 = statistics.median(sorted_lat)
    p95 = sorted_lat[int(len(sorted_lat) * 0.95)]
    p99 = sorted_lat[int(len(sorted_lat) * 0.99)]
    rps = args.requests / wall_time if wall_time > 0 else 0

    print(f"wall-clock time:  {wall_time:.2f}s")
    print(f"throughput:       {rps:.1f} req/s")
    print(f"latency p50:      {p50:.3f}s")
    print(f"latency p95:      {p95:.3f}s")
    print(f"latency p99:      {p99:.3f}s")


if __name__ == "__main__":
    main()
