import requests

from config import FINNHUB_API_KEY


PROFILE_URL = "https://finnhub.io/api/v1/stock/profile2"
QUOTE_URL = "https://finnhub.io/api/v1/quote"



def get_profile(symbol):

    response = requests.get(
        PROFILE_URL,
        params={
            "symbol": symbol,
            "token": FINNHUB_API_KEY
        },
        timeout=10
    )

    response.raise_for_status()

    return response.json()



def get_quote(symbol):

    response = requests.get(
        QUOTE_URL,
        params={
            "symbol": symbol,
            "token": FINNHUB_API_KEY
        },
        timeout=10
    )

    response.raise_for_status()

    return response.json()



def analyze_stock(symbol):

    score = 0

    reasons = []


    try:

        profile = get_profile(symbol)

        quote = get_quote(symbol)



        shares = profile.get(
            "shareOutstanding"
        )


        market_cap = profile.get(
            "marketCapitalization"
        )


        price = quote.get(
            "c"
        )


        previous_close = quote.get(
            "pc"
        )


        volume = quote.get(
            "v"
        )



        # =========================
        # Float proxy /15
        # =========================

        if shares:

            if shares < 5:

                score += 15

                reasons.append(
                    "Very low float (<5M shares)"
                )


            elif shares < 20:

                score += 10

                reasons.append(
                    "Low float (<20M shares)"
                )


            elif shares < 50:

                score += 5

                reasons.append(
                    "Moderate float (<50M shares)"
                )



        # =========================
        # Market cap /10
        # =========================

        if market_cap:

            if market_cap < 25:

                score += 10

                reasons.append(
                    "Small market cap (<$25M)"
                )


            elif market_cap < 100:

                score += 7

                reasons.append(
                    "Small cap (<$100M)"
                )


            elif market_cap < 500:

                score += 3



        # =========================
        # Liquidity /15
        # =========================

        if volume:

            if volume > 5000000:

                score += 15

                reasons.append(
                    "High liquidity (>5M volume)"
                )


            elif volume > 500000:

                score += 10

                reasons.append(
                    "Good liquidity (>500k volume)"
                )


            elif volume > 100000:

                score += 5

                reasons.append(
                    "Acceptable liquidity (>100k volume)"
                )



        # =========================
        # Price range /10
        # =========================

        if price:

            if 1 <= price <= 20:

                score += 10

                reasons.append(
                    "Momentum price range ($1-$20)"
                )


            elif 0.50 <= price < 1:

                score += 5



        # =========================
        # Momentum proxy /10
        # =========================

        if price and previous_close:

            change = (
                (price - previous_close)
                /
                previous_close
            ) * 100



            if change > 5:

                score += 10

                reasons.append(
                    "Positive daily momentum"
                )


            elif change > 0:

                score += 5

                reasons.append(
                    "Positive price action"
                )



        return {

            "symbol": symbol,

            "technical_score": score,

            "technical_reasons": reasons

        }



    except Exception as e:

        print(
            f"Technical error {symbol}: {e}"
        )


        return {

            "symbol": symbol,

            "technical_score": 0,

            "technical_reasons": [
                "Technical data unavailable"
            ]

        }