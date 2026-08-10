import sys
import os
import requests

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from config import FINNHUB_API_KEY
from catalyst import grade_catalyst


NEWS_URL = "https://finnhub.io/api/v1/company-news"


TICKERS = [
    "AMIX",
    "INLF",
    "STKH",
]


DAYS_BACK = 60



def get_news(symbol):

    from datetime import datetime, timedelta


    today = datetime.now().date()

    start = (
        today
        -
        timedelta(
            days=DAYS_BACK
        )
    )


    response = requests.get(

        NEWS_URL,

        params={

            "symbol": symbol,

            "from": start.isoformat(),

            "to": today.isoformat(),

            "token": FINNHUB_API_KEY

        },

        timeout=10

    )


    if response.status_code != 200:

        return []


    return response.json()



for ticker in TICKERS:


    print("\n==============================")

    print(
        "Ticker:",
        ticker
    )

    print(
        "=============================="
    )


    news = get_news(
        ticker
    )


    print(
        "Articles:",
        len(news)
    )


    for article in news:


        headline = article.get(
            "headline",
            ""
        )


        summary = article.get(
            "summary",
            ""
        )


        text = (

            headline

            +

            " "

            +

            summary

        )


        score, trigger, reasons = grade_catalyst(
            text
        )


        if score > 0:


            print("\n--- CATALYST FOUND ---")

            print(
                "Headline:",
                headline
            )

            print(
                "Score:",
                score
            )

            print(
                "Trigger:",
                trigger
            )

            for r in reasons:

                print(
                    " -",
                    r
                )



        else:

            print(
                ".",
                headline[:80]
            )