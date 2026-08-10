import requests
import json
import time

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from config import FINNHUB_API_KEY
from catalyst import grade_catalyst
from freshness import freshness_score
from news_filter import is_reaction_article
from notifier import send_email


print("FILTER SYSTEM: ACTIVE")


NEWS_URL = "https://finnhub.io/api/v1/company-news"

CANDIDATE_FILE = "data/candidates.json"

REQUEST_DELAY = 1.10

MIN_CATALYST_SCORE = 20
NEAR_MISS_SCORE = 10


TEST_MODE = False
TEST_LIMIT = 100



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

    today = datetime.now(
        eastern
    ).date()

    start_date = today - timedelta(
        days=3
    )

    return (
        start_date.isoformat(),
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



def send_catalyst_alert(
    ticker,
    headline,
    score,
    freshness,
    reasons
):

    body = f"""
🚨 SCANNER X CATALYST ALERT

Ticker:
{ticker}

Catalyst Score:
{score}/40

Freshness:
{freshness}

Reasons:
"""


    for reason in reasons:

        body += f"\n- {reason}"


    body += f"""

Headline:

{headline}

Time:

{datetime.now()}
"""


    send_email(
        f"🚨 Scanner X Alert - {ticker}",
        body
    )



def run_scanner():

    print("\n==============================")
    print(" Scanner X Catalyst Debug")
    print("==============================\n")


    candidates = load_candidates()


    if TEST_MODE:

        candidates = candidates[:TEST_LIMIT]

        print("MODE: TEST")

    else:

        print("MODE: FULL")


    print(
        "Universe:",
        len(candidates)
    )


    articles_found = 0
    qualified = 0
    reaction_rejected = 0
    catalyst_rejected = 0
    freshness_rejected = 0
    near_misses = 0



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


            timestamp = article.get(
                "datetime"
            )


            reaction, reason = is_reaction_article(
                headline
            )


            if reaction:

                reaction_rejected += 1

                continue



            text = (
                headline
                +
                " "
                +
                summary
            )


            catalyst_score, trigger, reasons = grade_catalyst(
                text
            )



            if catalyst_score >= NEAR_MISS_SCORE and catalyst_score < MIN_CATALYST_SCORE:

                near_misses += 1


                print("\n==============================")
                print("NEAR MISS")
                print("==============================")

                print(
                    "Ticker:",
                    ticker
                )

                print(
                    "Headline:",
                    headline
                )

                print(
                    "Score:",
                    catalyst_score
                )



            if catalyst_score < MIN_CATALYST_SCORE:

                catalyst_rejected += 1

                continue



            fresh_score, fresh_text = freshness_score(
                timestamp
            )


            if fresh_score == 0:

                freshness_rejected += 1

                continue



            qualified += 1


            print("\n==============================")
            print("QUALIFIED")
            print("==============================")


            print(
                "Ticker:",
                ticker
            )

            print(
                "Headline:",
                headline
            )

            print(
                "Catalyst Score:",
                catalyst_score
            )


            send_catalyst_alert(

                ticker,

                headline,

                catalyst_score,

                fresh_text,

                reasons

            )



        if index % 25 == 0:

            print(
                f"Processed {index}/{len(candidates)}"
            )


        time.sleep(
            REQUEST_DELAY
        )



    print("\n==============================")
    print(" Scanner Summary")
    print("==============================")


    print(
        "Articles found:",
        articles_found
    )


    print(
        "Qualified:",
        qualified
    )


    print(
        "Near misses:",
        near_misses
    )


    print(
        "Reaction rejected:",
        reaction_rejected
    )


    print(
        "Catalyst rejected:",
        catalyst_rejected
    )


    print(
        "Freshness rejected:",
        freshness_rejected
    )



if __name__ == "__main__":

    run_scanner()