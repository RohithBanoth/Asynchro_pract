# Scenario: Three customers order lunch from different restaurants.
# Run orders together while keeping preparation and packing in order.
import time
import asyncio
orders=[("Rohith", "pizza", 2), ("Anu", "salad", 0.5), ("Ravi", "burger", 1)]
# Synchronous Programming
def process_order(name, meal, seconds):
    print("Preparing", meal)
    time.sleep(seconds)
    print("Packing", meal)
    time.sleep(0.5)
    print(f"{name}, your {meal} is ready")
    return name
start=time.perf_counter()
customers=[]
for name, meal, seconds in orders:
    customer=process_order(name, meal, seconds)
    customers.append(customer)
print("Orders completed:", len(customers))
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_process_order(name, meal, seconds):
    print("Preparing", meal)
    await asyncio.sleep(seconds)
    print("Packing", meal)
    await asyncio.sleep(0.5)
    print(f"{name}, your {meal} is ready")
    return name
async def main():
    tasks=[]
    for name, meal, seconds in orders:
        task=asyncio.create_task(async_process_order(name, meal, seconds))
        tasks.append(task)
    customers=await asyncio.gather(*tasks)
    print("Orders completed:", len(customers))
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
