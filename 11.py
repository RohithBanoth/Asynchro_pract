# Scenario: A store confirms an order after payment.
# Use the payment receipt to confirm the order.
import time
import asyncio
# Synchronous Programming
def pay(amount):
    print("Charging Rs.", amount)
    time.sleep(1)
    return "R501"
def confirm(order_id, receipt):
    time.sleep(0.5)
    print(f"Order {order_id} confirmed with receipt {receipt}")
start=time.perf_counter()
receipt=pay(800)
confirm(101, receipt)
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_pay(amount):
    print("Charging Rs.", amount)
    await asyncio.sleep(1)
    return "R501"
async def async_confirm(order_id, receipt):
    await asyncio.sleep(0.5)
    print(f"Order {order_id} confirmed with receipt {receipt}")
async def main():
    receipt=await async_pay(800)
    await async_confirm(101, receipt)
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
