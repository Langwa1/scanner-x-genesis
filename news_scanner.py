import requests

from config import FINNHUB_API_KEY
from catalyst import grade_catalyst
from final_score import calculate_final_score


NEWS_URL = "https://finnhub.io/api/v1/news"


def get_news():

    response = requests.get(
        NEWS_URL,
        params={
            "category": "general",
            "token": FINNHUB_API_KEY,
        },
        timeout=10,
    )

    response.raise_for_status()

    return response.json()



def extract_ticker(article):

    related = article.get("related", "")

    if not related:
        return None

    symbols = [
        x.strip().upper()
        for x in related.split(",")
        if x.strip()
    ]

    return symbols[0] if symbols else None



def run_scanner():

    print("\n==============================")
    print(" Scanner X Genesis")
    print(" Catalyst Discovery Mode")
    print("==============================\n")


    news = get_news()

    matches = 0


    for article in news:

        headline = article.get("headline", "")


        catalyst_score, trigger, reasons = grade_catalyst(
            headline
        )


        if catalyst_score == 0:
            continue


        ticker = extract_ticker(article)


        if not ticker:
            continue


        result = calculate_final_score(
            ticker,
            catalyst_score,
            reasons
        )


        if not result:
            continue


        matches += 1


        print("=" * 70)

        print(f"Ticker: {result['symbol']}")

        print(
            f"Final Score: {result['final_score']}/100"
        )

        print(
            f"Catalyst: {result['catalyst_score']}/40"
        )

        print(
            f"Technical: {result['technical_score']}/60"
        )


        print("\nCatalyst:")
        for r in result["catalyst_reasons"]:
            print(f" - {r}")


        print("\nTechnical:")
        for r in result["technical_reasons"]:
            print(f" - {r}")


        print("\nHeadline:")
        print(headline)

        print("=" * 70)


    print(
        f"\nScanner matches: {matches}"
    )



if __name__ == "__main__":
    run_scanner()