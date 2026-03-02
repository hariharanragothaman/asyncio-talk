import asyncio

import pytest


@pytest.mark.asyncio
async def test_concurrent_sum():
    async def add(x, y):
        await asyncio.sleep(0.01)
        return x + y

    results = await asyncio.gather(*(add(i, 1) for i in range(5)))
    assert results == [1, 2, 3, 4, 5]
    assert sum(results) == 15


@pytest.mark.asyncio
async def test_gather_preserves_order():
    async def delayed_value(val: int, delay: float) -> int:
        await asyncio.sleep(delay)
        return val

    results = await asyncio.gather(
        delayed_value(1, 0.03),
        delayed_value(2, 0.01),
        delayed_value(3, 0.02),
    )
    assert results == [1, 2, 3]


@pytest.mark.asyncio
async def test_gather_with_return_exceptions():
    async def failing():
        raise ValueError("boom")

    async def ok():
        return 42

    results = await asyncio.gather(ok(), failing(), ok(), return_exceptions=True)
    assert results[0] == 42
    assert isinstance(results[1], ValueError)
    assert results[2] == 42
