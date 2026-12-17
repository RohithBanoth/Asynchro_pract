# Scenario: A courier looks up three customers.
# Return each name and address and print them in request order.
import time
import asyncio
customers={1: ("Anu", "Park Road"), 2: ("Ravi", "Hill Road"), 3: ("Priya", "Lake Road")}
# Synchronous Programming
def get_customer(customer_id, seconds):
    time.sleep(seconds)
    return customers[customer_id]
start=time.perf_counter()
results=[get_customer(1, 1), get_customer(2, 0.5), get_customer(3, 0.5)]
for name, address in results:
    print(name, address)
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_get_customer(customer_id, seconds):
    await asyncio.sleep(seconds)
    return customers[customer_id]
async def main():
    results=await asyncio.gather(
        async_get_customer(1, 1),
        async_get_customer(2, 0.5),
        async_get_customer(3, 0.5)
    )
    for name, address in results:
        print(name, address)
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
