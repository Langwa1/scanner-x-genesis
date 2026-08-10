import requests
import json
import os
import time


from config import FINNHUB_API_KEY
from symbols import build_market_symbols



PROFILE_URL = "https://finnhub.io/api/v1/stock/profile2"
QUOTE_URL = "https://finnhub.io/api/v1/quote"



CACHE_FILE = "data/candidates.json"



def get_quote(symbol):

    response = requests.get(
        QUOTE_URL,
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
        PROFILE_URL,
        params={
            "symbol": symbol,
            "token": FINNHUB_API_KEY,
        },
        timeout=10,
    )

    response.raise_for_status()

    return response.json()



def passes_filters(symbol):

    try:

        quote = get_quote(symbol)

        time.sleep(0.1)


        profile = get_profile(symbol)

        time.sleep(0.1)



        price = quote.get(
            "c"
        )


        market_cap = profile.get(
            "marketCapitalization"
        )


        shares = profile.get(
            "shareOutstanding"
        )



        if not price:
            return False, None



        if price < 0.50:
            return False, None


        if price > 20:
            return False, None



        if market_cap:

            if market_cap > 500:
                return False, None



        if shares:

            if shares > 50:
                return False, None



        return True, {

            "symbol": symbol,

            "company_name": profile.get(
                "name",
                ""
            ),

            "price": price,

            "market_cap": market_cap,

            "shares_outstanding": shares

        }



    except Exception:

        return False, None




def save_candidates(candidates):

    os.makedirs(
        "data",
        exist_ok=True
    )


    with open(
        CACHE_FILE,
        "w"
    ) as f:

        json.dump(
            candidates,
            f,
            indent=4
        )



def load_candidates():

    if not os.path.exists(
        CACHE_FILE
    ):

        return []


    with open(
        CACHE_FILE,
        "r"
    ) as f:

        return json.load(f)




def run():

    print("\n==============================")
    print(" Scanner X Universe Scanner")
    print("==============================\n")



    existing = load_candidates()


    if existing:

        print(
            f"Loaded cached candidates: {len(existing)}"
        )

        return existing



    symbols = build_market_symbols(
        FINNHUB_API_KEY
    )


    total = len(symbols)


    candidates = []



    for index, stock in enumerate(symbols):


        symbol = stock["symbol"]



        passed, data = passes_filters(
            symbol
        )



        if passed:

            candidates.append(
                data
            )


            print(
                f"FOUND: {symbol}"
            )



        if index % 50 == 0:

            print(
                f"Progress {index}/{total}"
            )

            save_candidates(
                candidates
            )



    save_candidates(
        candidates
    )



    print("\n==============================")

    print(
        f"Finished: {len(candidates)} candidates"
    )

    print("==============================")



    return candidates




if __name__ == "__main__":

    run()