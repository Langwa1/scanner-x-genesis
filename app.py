import requests
from datetime import datetime

from config import FINNHUB_API_KEY
from catalyst import grade_catalyst
from technical import passes_basic_filters
from scanner import score_stock


URL = "https://finnhub.io/api/v1/news?category=general"


def get_news():
    response = requests.get(
        URL,
        params={"token": FINNHUB_API_KEY},
        timeout=10
    )

    response.raise_for_status()
    return response.json()


def extract_ticker(article):
    related = article.get("related", "")

    if not related:
        return None

    symbols = [
        symbol.strip().upper()
        for symbol in related.split(",")
        if symbol.strip()
    ]

    return symbols[0] if symbols else None


def main():
    print("\nScanner X Genesis — Catalyst + Ticker Filter\n")

    news = get_news()

    catalyst_matches = 0
    scanner_matches = 0

    for article in news:
        headline = article.get("headline", "")

        grade, trigger = grade_catalyst(headline)

        if not grade:
            continue

        catalyst_matches += 1

        ticker = extract_ticker(article)

        if not ticker:
            continue

        passed, stock = passes_basic_filters(ticker)

        if not passed:
            continue

        score, reasons = score_stock(stock, grade)

        scanner_matches += 1

        timestamp = article.get("datetime", 0)

        released = (
            datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
            if timestamp
            else "Unknown"
        )

        print("=" * 80)
        print(f"Ticker: {ticker}")
        print(f"Company: {stock['company_name']}")
        print(f"Exchange: {stock['exchange']}")
        print(f"Price: ${stock['price']}")
        print(f"Market Cap: {stock['market_cap']}")
        print(f"Catalyst: {grade}")
        print(f"Trigger: {trigger}")
        print(f"Scanner X Score: {score}/100")

        print("\nScore Breakdown:")

        for reason in reasons:
            print(f"  - {reason}")

        print(f"\nHeadline: {headline}")
        print(f"Source: {article.get('source', 'Unknown')}")
        print(f"Time: {released}")
        print(f"URL: {article.get('url', '')}")
        print()

    print("=" * 80)
    print(f"\nCatalyst matches: {catalyst_matches}")
    print(f"Scanner X basic matches: {scanner_matches}")


if __name__ == "__main__":
    main()