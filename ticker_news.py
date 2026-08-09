import requests
from datetime import datetime

from config import FINNHUB_API_KEY
from catalyst import grade_catalyst
from final_score import calculate_final_score
from freshness import freshness_score
from watchlist import get_watchlist


NEWS_URL = "https://finnhub.io/api/v1/company-news"


def format_news_time(timestamp):

    if not timestamp:
        return "Unknown"

    dt = datetime.fromtimestamp(timestamp)

    return dt.strftime("%Y-%m-%d %H:%M:%S")



def get_company_news(symbol):

    response = requests.get(
        NEWS_URL,
        params={
            "symbol": symbol,
            "from": "2026-08-01",
            "to": "2026-08-09",
            "token": FINNHUB_API_KEY,
        },
        timeout=10,
    )

    response.raise_for_status()

    return response.json()



def article_matches_ticker(ticker, article):

    ticker = ticker.upper()

    headline = article.get(
        "headline",
        ""
    ).upper()

    summary = article.get(
        "summary",
        ""
    ).upper()

    related = article.get(
        "related",
        ""
    ).upper()


    return (
        ticker in headline
        or ticker in summary
        or ticker in related
    )



def run():

    print("\n==============================")
    print(" Scanner X Ticker News Scan")
    print("==============================\n")


    candidates = {}


    for ticker in get_watchlist():

        try:

            news = get_company_news(ticker)

        except Exception as e:

            print(f"News error for {ticker}: {e}")
            continue



        for article in news:


            if not article_matches_ticker(ticker, article):
                continue


            headline = article.get(
                "headline",
                ""
            )


            timestamp = article.get(
                "datetime"
            )


            news_time = format_news_time(
                timestamp
            )


            catalyst_score, trigger, catalyst_reasons = grade_catalyst(
                headline
            )


            if catalyst_score == 0:
                continue



            fresh_score, fresh_reason = freshness_score(
                timestamp
            )


            reasons = catalyst_reasons.copy()

            reasons.append(
                fresh_reason
            )



            result = calculate_final_score(
                ticker,
                catalyst_score,
                fresh_score,
                reasons
            )


            if not result:
                continue



            result["headline"] = headline
            result["news_time"] = news_time



            if (
                ticker not in candidates
                or result["raw_score"]
                > candidates[ticker]["raw_score"]
            ):

                candidates[ticker] = result



    if not candidates:

        print("No Scanner X candidates found.")
        return



    ranked = sorted(
        candidates.values(),
        key=lambda x: x["raw_score"],
        reverse=True
    )


    print("\n==============================")
    print(" Scanner X Top Candidates")
    print("==============================\n")



    for result in ranked:

        print("=" * 70)

        print(f"Ticker: {result['symbol']}")

        print(
            f"RAW SCORE: {result['raw_score']}/110"
        )

        print(
            f"Technical: {result['technical_score']}/60"
        )

        print(
            f"Catalyst: {result['catalyst_score']}/40"
        )

        print(
            f"Freshness: {result['freshness_score']}/10"
        )

        print(
            f"News released: {result['news_time']}"
        )


        print("\nCatalyst:")

        for item in result["catalyst_reasons"]:
            print(f" - {item}")


        print("\nTechnical:")

        for item in result["technical_reasons"]:
            print(f" - {item}")


        print("\nHeadline:")
        print(result["headline"])

        print("=" * 70)



if __name__ == "__main__":
    run()