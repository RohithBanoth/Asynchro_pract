# Scenario: A shopper checks three products.
# Find out which items are in stock without waiting between checks.
import time
import asyncio
stock={"Pen": 8, "Book": 0, "Bag": 2}
# Synchronous Programming
def check_stock(product):
    time.sleep(0.5)
    if stock[product] > 0:
        print(product, "is available")
    else:
        print(product, "is out of stock")
start=time.perf_counter()
check_stock("Pen")
check_stock("Book")
check_stock("Bag")
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_check_stock(product):
    await asyncio.sleep(0.5)
    if stock[product] > 0:
        print(product, "is available")
    else:
        print(product, "is out of stock")
async def main():
    await asyncio.gather(
        async_check_stock("Pen"),
        async_check_stock("Book"),
        async_check_stock("Bag")
    )
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
