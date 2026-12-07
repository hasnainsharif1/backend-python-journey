# # import time

# # def fetch_data(name):
# #     print(f"Fetching {name}")
# #     time.sleep(2)
# #     print(f"Completed {name}")

# # fetch_data("A")
# # fetch_data("B")
# # fetch_data("C")


import asyncio

async def fetch_data(name):
    print(f"Fetching {name}")
    await asyncio.sleep(2)
    print(f"Completed {name}")

async def main():
    await asyncio.gather(
        fetch_data("A"),
        fetch_data("B"),
        fetch_data("C")
    )

asyncio.run(main())


