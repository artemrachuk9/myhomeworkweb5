class CurrencyModel:
    @staticmethod
    def extract(date, data):
        result = {date: {}}
        for rate in data.get("exchangeRate", []):
            if rate.get("currency") in ["USD", "EUR"]:
                result[date][rate["currency"]] = {
                    "sale": rate.get("saleRate"),
                    "purchase": rate.get("purchaseRate")
                }
        return result