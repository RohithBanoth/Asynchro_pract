# Scenario: A student uploads an assignment and submits it.
# Keep the two steps in order in both versions.
import time
import asyncio
# Synchronous Programming
def upload():
    print("Uploading homework")
    time.sleep(1)
    print("Upload complete")
def submit():
    print("Submitting homework")
    time.sleep(0.5)
    print("Assignment submitted")
start=time.perf_counter()
upload()
submit()
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_upload():
    print("Uploading homework")
    await asyncio.sleep(1)
    print("Upload complete")
async def async_submit():
    print("Submitting homework")
    await asyncio.sleep(0.5)
    print("Assignment submitted")
async def main():
    await async_upload()
    await async_submit()
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
