import pytest
import asyncio

@pytest.mark.asyncio
async def test_concurrent_sum():
    async def add(x, y):
        await asyncio.sleep(0.01)
        return x + y
    xs = await asyncio.gather(*(add(i, 1) for i in range(5)))  # 1..5
    assert sum(xs) == 15
