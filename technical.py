import requests
from config import FINNHUB_API_KEY


BASE_URL = "https://finnhub.io/api/v1"


def get_quote(symbol):
    response = requests.get(
        f"{BASE_URL}/quote",
        params={
            "symbol": symbol,
            "token": FINNHUB_API_KEY,
        },
        timeout=10,
    )

    response.raise_for_status()
    return response.json()


def get_profile(symbol):
    response = requests.get(
        f"{BASE_URL}/stock/profile2",
        params={
            "symbol": symbol,
            "token": FINNHUB_API_KEY,
        },
        timeout=10,
    )

    response.raise_for_status()
    return response.json()


def passes_basic_filters(symbol):
    try:
        quote = get_quote(symbol)
        profile = get_profile(symbol)

        price = quote.get("c")
        market_cap = profile.get("marketCapitalization")
        exchange = profile.get("exchange", "")

        if not price or price <= 0:
            return False, {}

        if price > 20:
            return False, {}

        if "NASDAQ" not in exchange.upper() and "NYSE" not in exchange.upper():
            return False, {}

        return True, {
            "symbol": symbol,
            "price": price,
            "market_cap": market_cap,
            "exchange": exchange,
            "company_name": profile.get("name", ""),
            "float_millions": None,
        }

    except Exception as e:
        print(f"Technical lookup failed for {symbol}: {e}")
        return False, {}