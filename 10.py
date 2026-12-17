# Scenario: A dashboard loads three reports at different speeds.
# Watch how the waiting times affect the order of results.
import time
import asyncio
# Synchronous Programming
def fetch(report, seconds):
    print("Loading", report)
    time.sleep(seconds)
    print("Received", report)
start=time.perf_counter()
fetch("Sales", 2)
fetch("Stock", 0.5)
fetch("Returns", 1)
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_fetch(report, seconds):
    print("Loading", report)
    await asyncio.sleep(seconds)
    print("Received", report)
async def main():
    await asyncio.gather(
        async_fetch("Sales", 2),
        async_fetch("Stock", 0.5),
        async_fetch("Returns", 1)
    )
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
