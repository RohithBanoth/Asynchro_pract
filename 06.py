# Scenario: A cafe prepares two orders using separate appliances.
# Start the toast while the coffee is brewing.
import time
import asyncio
# Synchronous Programming
def prepare(item, seconds):
    print("Preparing", item)
    time.sleep(seconds)
    print(item, "is ready")
start=time.perf_counter()
prepare("Coffee", 1.5)
prepare("Toast", 1)
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_prepare(item, seconds):
    print("Preparing", item)
    await asyncio.sleep(seconds)
    print(item, "is ready")
async def main():
    await asyncio.gather(
        async_prepare("Coffee", 1.5),
        async_prepare("Toast", 1)
    )
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
