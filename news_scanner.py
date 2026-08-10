import requests
import json
import time

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from config import FINNHUB_API_KEY
from catalyst import grade_catalyst


NEWS_URL = "https://finnhub.io/api/v1/company-news"

CANDIDATE_FILE = "data/candidates.json"

REQUEST_DELAY = 1.10



def load_candidates():

    with open(
        CANDIDATE_FILE,
        "r"
    ) as file:

        return json.load(file)



def get_date_range():

    eastern = ZoneInfo(
        "America/New_York"
    )

    now = datetime.now(
        eastern
    )

    today = now.date()

    yesterday = today - timedelta(
        days=1
    )

    return (
        yesterday.isoformat(),
        today.isoformat()
    )



def get_company_news(symbol):

    from_date, to_date = get_date_range()


    response = requests.get(

        NEWS_URL,

        params={

            "symbol": symbol,

            "from": from_date,

            "to": to_date,

            "token": FINNHUB_API_KEY

        },

        timeout=10

    )


    if response.status_code != 200:

        return []


    return response.json()



def run_scanner():


    print(
        "\n=============================="
    )

    print(
        " Scanner X Catalyst Debug"
    )

    print(
        "==============================\n"
    )


    candidates = load_candidates()


    print(
        "Universe:",
        len(candidates)
    )



    articles_found = 0

    catalyst_hits = 0

    rejected = 0



    for index, stock in enumerate(candidates):


        ticker = stock["symbol"]


        news = get_company_news(
            ticker
        )


        for article in news:


            articles_found += 1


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



            print("\n------------------------------")

            print(
                "Ticker:",
                ticker
            )

            print(
                "Headline:",
                headline
            )

            print(
                "Catalyst score:",
                score
            )



            if score > 0:


                catalyst_hits += 1


                print(
                    "STATUS: ACCEPTED"
                )


                for r in reasons:

                    print(
                        " -",
                        r
                    )


            else:


                rejected += 1


                print(
                    "STATUS: REJECTED"
                )



        if index % 25 == 0:

            print(
                f"\nProcessed {index}/{len(candidates)}"
            )



        time.sleep(
            REQUEST_DELAY
        )



    print(
        "\n=============================="
    )

    print(
        "Summary"
    )

    print(
        "=============================="
    )


    print(
        "Articles found:",
        articles_found
    )


    print(
        "Catalyst hits:",
        catalyst_hits
    )


    print(
        "Rejected:",
        rejected
    )



if __name__ == "__main__":

    run_scanner()