import asyncio

async def greet():
    return "Hello World"

async def main():
    coroutine = greet()

    print(type(coroutine))

    result = await coroutine
    print(result)

asyncio.run(main())