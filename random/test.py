import test2
import asyncio

async def ainput():
    x = input("enter a num:")
    await asyncio.sleep(3)
    return x
    

async def main():

    while True:
        x = await ainput() 
        if x == "exit":
            break
        test2.mylist.append(x)
        asyncio.create_task( test2.print_mylist(test2.mylist))


asyncio.run(main())