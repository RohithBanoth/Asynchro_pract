# Scenario: A manager looks up one employee by ID.
# Return the same employee details in both versions.
import time
import asyncio
employees={101: ("Rohith", "Sales"), 102: ("Anu", "Support")}
# Synchronous Programming
def get_employee(employee_id):
    time.sleep(1)
    return employees[employee_id]
start=time.perf_counter()
name, department=get_employee(102)
print(name, department)
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_get_employee(employee_id):
    await asyncio.sleep(1)
    return employees[employee_id]
async def main():
    name, department=await async_get_employee(102)
    print(name, department)
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
