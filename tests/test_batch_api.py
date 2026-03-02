import asyncio

import pytest


@pytest.mark.asyncio
async def test_semaphore_limits_concurrency():
    """Verify that a semaphore actually bounds the number of concurrent tasks."""
    max_concurrent = 0
    current = 0
    lock = asyncio.Lock()

    async def tracked_task(sem: asyncio.Semaphore):
        nonlocal max_concurrent, current
        async with sem:
            async with lock:
                current += 1
                if current > max_concurrent:
                    max_concurrent = current
            await asyncio.sleep(0.02)
            async with lock:
                current -= 1

    sem = asyncio.Semaphore(3)
    await asyncio.gather(*(tracked_task(sem) for _ in range(10)))
    assert max_concurrent <= 3


@pytest.mark.asyncio
async def test_queue_producer_consumer():
    """Verify items flow correctly through an asyncio.Queue."""
    queue: asyncio.Queue[int | None] = asyncio.Queue()
    collected: list[int] = []

    async def producer():
        for i in range(5):
            await queue.put(i)
        await queue.put(None)

    async def consumer():
        while True:
            item = await queue.get()
            if item is None:
                queue.task_done()
                break
            collected.append(item)
            queue.task_done()

    await asyncio.gather(producer(), consumer())
    assert collected == [0, 1, 2, 3, 4]


@pytest.mark.asyncio
async def test_retry_logic():
    """Simulate retry behavior: succeed on the 3rd attempt."""
    attempts = 0

    async def flaky_operation():
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ConnectionError("transient failure")
        return "success"

    result = None
    for attempt in range(3):
        try:
            result = await flaky_operation()
            break
        except ConnectionError:
            await asyncio.sleep(0.01 * (attempt + 1))

    assert result == "success"
    assert attempts == 3
