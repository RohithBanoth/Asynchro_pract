# Scenario: A school sends exam reminders to four students.
# Use a loop to prepare a reminder for each student.
import time
import asyncio
students=["Anu", "Ravi", "Rahul", "Priya"]
# Synchronous Programming
def notify(name):
    time.sleep(0.5)
    print(f"{name}, your exam starts at 9 AM")
start=time.perf_counter()
for name in students:
    notify(name)
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_notify(name):
    await asyncio.sleep(0.5)
    print(f"{name}, your exam starts at 9 AM")
async def main():
    reminders=[]
    for name in students:
        reminders.append(async_notify(name))
    await asyncio.gather(*reminders)
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
