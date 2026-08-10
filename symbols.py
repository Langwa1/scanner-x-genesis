import requests


FINNHUB_SYMBOL_URL = "https://finnhub.io/api/v1/stock/symbol"



def get_us_symbols(token):

    response = requests.get(
        FINNHUB_SYMBOL_URL,
        params={
            "exchange": "US",
            "token": token,
        },
        timeout=30,
    )

    response.raise_for_status()

    return response.json()



def clean_symbols(symbols):

    cleaned = []

    seen = set()


    for stock in symbols:

        symbol = stock.get(
            "symbol",
            ""
        )


        company_name = stock.get(
            "description",
            ""
        )


        stock_type = stock.get(
            "type",
            ""
        )


        exchange = stock.get(
            "exchange",
            ""
        )


        if not symbol:
            continue


        # Keep only common stocks

        if stock_type != "Common Stock":
            continue


        # Remove duplicates

        if symbol in seen:
            continue


        seen.add(symbol)


        cleaned.append({

            "symbol": symbol,

            "company_name": company_name,

            "exchange": exchange

        })


    return cleaned



def build_market_symbols(token):

    print(
        "Loading US stock universe..."
    )


    try:

        symbols = get_us_symbols(
            token
        )


        stocks = clean_symbols(
            symbols
        )


        print(
            f"{len(stocks)} US stocks loaded"
        )


        return stocks



    except Exception as e:

        print(
            f"Universe loading failed: {e}"
        )

        return []