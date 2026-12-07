import asyncio

async def work(name):
    await asyncio.sleep(2)
    return f"{name} completed"

async def main():
    task1 = asyncio.create_task(work("A"))
    task2 = asyncio.create_task(work("B"))

    result1 = await task1
    result2 = await task2

    print(result1, result2)

asyncio.run(main())