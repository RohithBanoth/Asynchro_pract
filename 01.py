# Scenario: A student downloads one PDF.
# See how long a single download takes in each version.
import time
import asyncio
# Synchronous Programming
def download():
    print("Downloading notes.pdf")
    time.sleep(1)
    print("Download complete")
start=time.perf_counter()
download()
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_download():
    print("Downloading notes.pdf")
    await asyncio.sleep(1)
    print("Download complete")
async def main():
    await async_download()
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
