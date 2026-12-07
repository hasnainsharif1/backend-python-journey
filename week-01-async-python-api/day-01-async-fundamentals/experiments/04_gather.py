import asyncio


async def work(name):
    await asyncio.sleep(2)
    return f"{name} completed"


async def main():
    tasks = [work(str(i)) for i in range(20)]
    results = await asyncio.gather(*tasks)
    print(results)


if __name__ == "__main__":
    asyncio.run(main())
