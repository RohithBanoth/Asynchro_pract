# Scenario: Two customers need welcome emails.
# Try sending the emails one at a time and together.
import time
import asyncio
# Synchronous Programming
def send_email(name):
    print(f"Sending email to {name}")
    time.sleep(1)
    print(f"Email sent to {name}")
start=time.perf_counter()
send_email("Rohith")
send_email("Rahul")
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_send_email(name):
    print(f"Sending email to {name}")
    await asyncio.sleep(1)
    print(f"Email sent to {name}")
async def main():
    await asyncio.gather(
        async_send_email("Rohith"),
        async_send_email("Rahul")
    )
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
