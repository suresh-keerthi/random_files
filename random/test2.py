print("imported test")
import asyncio

mylist=[]

async def print_mylist(some_list):
    await asyncio.sleep(1)
    print(some_list)