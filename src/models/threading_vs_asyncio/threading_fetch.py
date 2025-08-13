import time
import concurrent.futures as cf
import requests

URLS = [f"https://httpbin.org/delay/0.2" for _ in range(50)]

def fetch(url: str) -> int:
    r = requests.get(url, timeout=10)
    return r.status_code

def main(max_workers: int = 20):
    start = time.perf_counter()
    with cf.ThreadPoolExecutor(max_workers=max_workers) as ex:
        statuses = list(ex.map(fetch, URLS))
    dur = time.perf_counter() - start
    print(f"threads: fetched {len(statuses)} URLs in {dur:.2f}s with {max_workers} workers")

if __name__ == "__main__":
    main()
