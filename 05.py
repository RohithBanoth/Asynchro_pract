# Scenario: A traveler downloads three files for a trip.
# Compare three separate waits with three overlapping waits.
import time
import asyncio
# Synchronous Programming
def download(filename):
    print("Downloading", filename)
    time.sleep(1)
    print("Saved", filename)
start=time.perf_counter()
download("map.png")
download("ticket.pdf")
download("guide.pdf")
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_download(filename):
    print("Downloading", filename)
    await asyncio.sleep(1)
    print("Saved", filename)
async def main():
    await asyncio.gather(
        async_download("map.png"),
        async_download("ticket.pdf"),
        async_download("guide.pdf")
    )
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
