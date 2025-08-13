import time
import requests

URLS = [f"https://httpbin.org/delay/0.2" for _ in range(20)]

def fetch(url: str) -> int:
    r = requests.get(url, timeout=10)
    return r.status_code

def main():
    start = time.perf_counter()
    statuses = [fetch(u) for u in URLS]
    dur = time.perf_counter() - start
    print(f"sync: fetched {len(statuses)} URLs in {dur:.2f}s")

if __name__ == "__main__":
    main()
