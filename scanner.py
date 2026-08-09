def score_stock(stock, catalyst_grade):
    score = 0
    reasons = []

    # Catalyst score
    catalyst_points = {
        "A+": 35,
        "A": 30,
        "A-": 25,
        "B": 15,
    }

    points = catalyst_points.get(catalyst_grade, 0)
    score += points
    reasons.append(f"Catalyst {catalyst_grade}: +{points}")

    # Price
    price = stock.get("price")

    if price is not None:
        if 2 <= price <= 10:
            score += 15
            reasons.append("Price $2-$10: +15")
        elif 0 < price <= 20:
            score += 8
            reasons.append("Price under $20: +8")

    # Market cap
    market_cap = stock.get("market_cap")

    if market_cap:
        # Finnhub market cap is usually in millions
        if market_cap <= 50:
            score += 20
            reasons.append("Market cap <= $50M: +20")
        elif market_cap <= 200:
            score += 12
            reasons.append("Market cap <= $200M: +12")
        elif market_cap <= 500:
            score += 5
            reasons.append("Market cap <= $500M: +5")

    # Exchange
    exchange = stock.get("exchange", "").upper()

    if "NASDAQ" in exchange or "NYSE" in exchange:
        score += 10
        reasons.append("NASDAQ/NYSE: +10")

    # Float
    float_millions = stock.get("float_millions")

    if float_millions is not None:
        if float_millions <= 5:
            score += 20
            reasons.append("Float <= 5M: +20")
        elif float_millions <= 20:
            score += 12
            reasons.append("Float <= 20M: +12")
        else:
            score -= 10
            reasons.append("Float > 20M: -10")
    else:
        reasons.append("Float unknown: +0")

    return min(score, 100), reasons