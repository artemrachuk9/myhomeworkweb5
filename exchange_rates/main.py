import sys
import asyncio
from services.exchange_service import ExchangeService

async def main():
    try:
        days = int(sys.argv[1])
        if not 1 <= days <= 10:
            raise ValueError("Кількість днів має бути від 1 до 10.")
    except (IndexError, ValueError):
        print("❌ Використання: py main.py <кількість_днів_1-10>")
        return

    service = ExchangeService()
    results = await service.get_rates(days)
    print(results)

if __name__ == "__main__":
    asyncio.run(main())