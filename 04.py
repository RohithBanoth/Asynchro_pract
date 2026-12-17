# Scenario: Two students upload assignments of different sizes.
# See which student finishes first in each version.
import time
import asyncio
# Synchronous Programming
def upload(name, seconds):
    print(f"{name} started uploading")
    time.sleep(seconds)
    print(f"{name} finished uploading")
start=time.perf_counter()
upload("Asha", 2)
upload("Ravi", 1)
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_upload(name, seconds):
    print(f"{name} started uploading")
    await asyncio.sleep(seconds)
    print(f"{name} finished uploading")
async def main():
    await asyncio.gather(
        async_upload("Asha", 2),
        async_upload("Ravi", 1)
    )
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
