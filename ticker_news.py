import requests
import json

from config import FINNHUB_API_KEY


NEWS_URL = "https://finnhub.io/api/v1/company-news"

CANDIDATE_FILE = "data/candidates.json"



def load_candidates():

    with open(CANDIDATE_FILE,"r") as f:

        return json.load(f)



def get_company_news(symbol):

    r = requests.get(
        NEWS_URL,
        params={
            "symbol": symbol,
            "from": "2026-07-01",
            "to": "2026-08-09",
            "token": FINNHUB_API_KEY
        },
        timeout=10
    )

    return r.json()



def run():

    stocks = load_candidates()

    count = 0


    for stock in stocks[:20]:

        ticker = stock["symbol"]

        news = get_company_news(
            ticker
        )


        print("\n", ticker)

        print(
            "Articles:",
            len(news)
        )


        if len(news) > 0:

            print(
                news[0].get("headline")
            )


        count += len(news)



    print(
        "\nTotal articles:",
        count
    )



if __name__ == "__main__":

    run()