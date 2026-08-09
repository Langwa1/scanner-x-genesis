import requests
import yfinance as yf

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


def get_shares_outstanding(symbol):
    """
    Returns shares outstanding in millions.
    Uses Finnhub first, Yahoo Finance as backup.
    """

    # Finnhub attempt
    try:
        response = requests.get(
            f"{BASE_URL}/stock/metric",
            params={
                "symbol": symbol,
                "metric": "all",
                "token": FINNHUB_API_KEY,
            },
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()
        metrics = data.get("metric", {})

        shares = metrics.get("shareOutstanding")

        if shares:
            return shares

    except Exception:
        pass


    # Yahoo fallback
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info

        shares = info.get("sharesOutstanding")

        if shares:
            return shares / 1_000_000

    except Exception as e:
        print(f"Yahoo shares lookup failed for {symbol}: {e}")


    return None


def get_volume(symbol):
    """
    Returns daily volume history.
    """

    try:
        data = yf.download(
            symbol,
            period="2mo",
            interval="1d",
            progress=False,
            auto_adjust=False,
        )

        if data.empty:
            return []

        volumes = data["Volume"]

        # Fix for newer yfinance versions
        if hasattr(volumes, "columns"):
            volumes = volumes.iloc[:, 0]

        return volumes.tolist()

    except Exception as e:
        print(f"Yahoo volume lookup failed for {symbol}: {e}")
        return []


def passes_basic_filters(symbol):

    try:

        quote = get_quote(symbol)
        profile = get_profile(symbol)

        shares_outstanding = get_shares_outstanding(symbol)
        volumes = get_volume(symbol)


        price = quote.get("c")
        market_cap = profile.get("marketCapitalization")
        exchange = profile.get("exchange", "")


        # -------------------------
        # Price filter
        # -------------------------

        if not price or price <= 0:
            return False, {}

        if price > 20:
            return False, {}


        # -------------------------
        # Exchange filter
        # -------------------------

        if (
            "NASDAQ" not in exchange.upper()
            and "NYSE" not in exchange.upper()
        ):
            return False, {}


        # -------------------------
        # Volume information
        # -------------------------

        average_volume = None

        if len(volumes) >= 10:
            average_volume = sum(volumes[-10:]) / 10


        # -------------------------
        # Float proxy
        # -------------------------

        float_millions = shares_outstanding


        # -------------------------
        # Scanner X data object
        # -------------------------

        return True, {

            "symbol": symbol,

            "price": price,

            "market_cap": market_cap,

            "company_name": profile.get("name", ""),

            "exchange": exchange,

            "shares_outstanding": shares_outstanding,

            "float_millions": float_millions,

            "average_volume": average_volume,

        }


    except Exception as e:
        print(f"Technical lookup failed for {symbol}: {e}")
        return False, {}