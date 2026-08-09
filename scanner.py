from technical import passes_basic_filters


def score_stock(stock):
    """
    Scanner X Technical Scoring Engine

    Maximum technical score: 60 points
    """

    score = 0
    reasons = []


    # -------------------------
    # Float / Supply
    # -------------------------

    float_size = stock.get("float_millions")

    if float_size:

        if float_size < 5:
            score += 25
            reasons.append("Very low float (<5M shares)")

        elif float_size < 20:
            score += 15
            reasons.append("Low float (<20M shares)")

        elif float_size < 50:
            score += 5
            reasons.append("Medium float (<50M shares)")



    # -------------------------
    # Market Cap
    # -------------------------

    market_cap = stock.get("market_cap")

    if market_cap:

        if market_cap < 25:
            score += 15
            reasons.append("Small market cap (<$25M)")

        elif market_cap < 100:
            score += 10
            reasons.append("Small cap (<$100M)")

        elif market_cap < 500:
            score += 5
            reasons.append("Mid cap (<$500M)")



    # -------------------------
    # Price
    # -------------------------

    price = stock.get("price")

    if price:

        if 1 <= price <= 10:
            score += 10
            reasons.append("Ideal momentum price range ($1-$10)")

        elif 0.50 <= price < 1:
            score += 8
            reasons.append("High volatility low price range ($0.50-$1)")

        elif 10 < price <= 20:
            score += 7
            reasons.append("Momentum price range ($10-$20)")

        elif 20 < price <= 50:
            score += 5
            reasons.append("Higher price momentum candidate ($20-$50)")



    # -------------------------
    # Volume
    # (confirmation only)
    # -------------------------

    avg_volume = stock.get("average_volume")

    if avg_volume:

        if avg_volume > 5_000_000:
            score += 10
            reasons.append("High liquidity (>5M avg volume)")

        elif avg_volume > 1_000_000:
            score += 5
            reasons.append("Good liquidity (>1M avg volume)")



    return score, reasons



def analyze_stock(symbol):

    passed, stock = passes_basic_filters(symbol)

    if not passed:
        return None


    score, reasons = score_stock(stock)


    return {
        "stock": stock,
        "technical_score": score,
        "reasons": reasons
    }