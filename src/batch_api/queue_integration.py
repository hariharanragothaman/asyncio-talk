import asyncio
import random
import time


async def main():
    queue: asyncio.Queue[dict | None] = asyncio.Queue()
    user_ids = [1, 2, 3]

    start = time.perf_counter()
    await asyncio.gather(
        producer(queue, user_ids),
        *(consumer(queue) for _ in user_ids),
    )
    end = time.perf_counter()
    print(f"\n==> Total time: {end - start:.2f} seconds")


async def producer(queue: asyncio.Queue[dict | None], user_ids: list[int]):
    async def fetch_user(user_id: int):
        delay = random.uniform(0.5, 2.0)
        print(f"Producer: fetching user by {user_id=}...")
        await asyncio.sleep(delay)
        user = {"id": user_id, "name": f"User{user_id}"}
        print(f"Producer: fetched user with {user_id=} (done in {delay:.1f}s)")
        await queue.put(user)

    await asyncio.gather(*(fetch_user(uid) for uid in user_ids))
    for _ in range(len(user_ids)):
        await queue.put(None)


async def consumer(queue: asyncio.Queue[dict | None]):
    while True:
        user = await queue.get()
        if user is None:
            queue.task_done()
            break
        try:
            delay = random.uniform(0.5, 2.0)
            print(f"Consumer: retrieving posts for {user['name']}...")
            await asyncio.sleep(delay)
            posts = [f"Post {i} by {user['name']}" for i in range(1, 3)]
            print(
                f"Consumer: got {len(posts)} posts by {user['name']}"
                f" (done in {delay:.1f}s):"
            )
            for post in posts:
                print(f"  - {post}")
        finally:
            queue.task_done()


if __name__ == "__main__":
    random.seed(444)
    asyncio.run(main())
