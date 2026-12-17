# Scenario: Three customers pay from separate wallets.
# Handle one failed payment and let the others finish.
import time
import asyncio
# Synchronous Programming
def charge(amount, balance):
    time.sleep(1)
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance-amount
def pay(name, amount, balance):
    try:
        remaining=charge(amount, balance)
        print(f"{name} paid. Balance: {remaining}")
    except ValueError as error:
        print(f"{name} could not pay: {error}")
start=time.perf_counter()
pay("Anu", 200, 500)
pay("Ravi", 600, 400)
pay("Priya", 300, 800)
end=time.perf_counter()
print(f"Synchronous time: {end-start:.2f} seconds")
# Asynchronous Programming
async def async_charge(amount, balance):
    await asyncio.sleep(1)
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance-amount
async def async_pay(name, amount, balance):
    try:
        remaining=await async_charge(amount, balance)
        print(f"{name} paid. Balance: {remaining}")
    except ValueError as error:
        print(f"{name} could not pay: {error}")
async def main():
    await asyncio.gather(
        async_pay("Anu", 200, 500),
        async_pay("Ravi", 600, 400),
        async_pay("Priya", 300, 800)
    )
start=time.perf_counter()
asyncio.run(main())
end=time.perf_counter()
print(f"Asynchronous time: {end-start:.2f} seconds")
