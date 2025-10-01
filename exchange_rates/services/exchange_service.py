import aiohttp
from models.currency_model import CurrencyModel
from utils.date_utils import get_recent_dates
import asyncio

class ExchangeService:
    BASE_URL = "https://api.privatbank.ua/p24api/exchange_rates?json&date="

    async def fetch(self, session, date_str):
        url = f"{self.BASE_URL}{date_str}"
        try:
            async with session.get(url) as response:
                if response.status != 200:
                    raise Exception(f"HTTP {response.status}")
                data = await response.json()
                return CurrencyModel.extract(date_str, data)
        except Exception as e:
            print(f"⚠️ Помилка для {date_str}: {e}")
            return None

    async def get_rates(self, days):
        dates = get_recent_dates(days)
        async with aiohttp.ClientSession() as session:
            tasks = [self.fetch(session, date) for date in dates]
            results = await asyncio.gather(*tasks)
            return [r for r in results if r]