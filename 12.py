# Scenario: A student sends a message while downloading a video.
# Use create_task to keep the download running during the message.
import time
import asyncio
# Synchronous Programming
def download():
    print("Downloading lesson.mp4")
    time.sleep(2)
    print("Video saved")
def send_message():
    time.sleep(0.5)
    print("Message sent to the study group")
start=time.perf_counter()
download()
send_message()
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_download():
    print("Downloading lesson.mp4")
    await asyncio.sleep(2)
    print("Video saved")
async def async_send_message():
    await asyncio.sleep(0.5)
    print("Message sent to the study group")
async def main():
    task=asyncio.create_task(async_download())
    await async_send_message()
    await task
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
