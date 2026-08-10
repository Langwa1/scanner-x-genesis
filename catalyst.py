# Scanner X Catalyst Engine v6
# Catalyst discovery only
# No technical analysis


import re



POSITIVE_CATALYSTS = [

    {
        "score": 40,
        "category": "FDA / Regulatory",
        "keywords": [
            "fda approval",
            "fda approved",
            "fda approves",
            "fda clears",
            "fda cleared",
            "fda clearance",
            "regulatory approval",
            "regulatory clearance",
            "authorization received",
        ]
    },


    {
        "score": 35,
        "category": "Clinical Results",
        "keywords": [
            "positive phase 3",
            "successful phase 3",
            "positive phase 2",
            "successful phase 2",
            "positive clinical results",
            "trial met primary endpoint",
            "met primary endpoint",
        ]
    },


    {
        "score": 30,
        "category": "Patent / IP",
        "keywords": [
            "patent allowance",
            "patent granted",
            "patent issued",
            "granted patent",
            "awarded patent",
            "receives patent",
            "received patent",
            "obtains patent",
            "obtained patent",
            "patent for",
        ]
    },


    {
        "score": 30,
        "category": "Major Contract",
        "keywords": [
            "government contract",
            "major contract",
            "large contract",
            "purchase order",
            "secured contract",
            "awarded contract",
            "wins contract",
        ]
    },


    {
        "score": 25,
        "category": "Partnership",
        "keywords": [
            "strategic partnership",
            "strategic agreement",
            "collaboration agreement",
            "licensing agreement",
            "exclusive agreement",
            "joint venture",
        ]
    },


    {
        "score": 25,
        "category": "M&A",
        "keywords": [
            "acquisition",
            "acquires",
            "acquired",
            "to acquire",
            "merger agreement",
            "definitive agreement",
        ]
    },


    {
        "score": 22,
        "category": "Strategic Expansion",
        "keywords": [
            "strategic entry",
            "strategic expansion",
            "enters new market",
            "market entry",
            "expands into",
            "strategic layout",
        ]
    },


    {
        "score": 22,
        "category": "Commercial Milestone",
        "keywords": [
            "first commercial sale",
            "commercial launch",
            "commercial delivery",
            "commercial delivery confirmation",
            "first order",
            "initial order",
            "customer order",
            "first customer",
            "first shipment",
        ]
    },


    {
        "score": 15,
        "category": "Financial Strength",
        "keywords": [
            "record revenue",
            "raised guidance",
            "raises guidance",
            "revenue growth",
        ]
    },


    {
        "score": 10,
        "category": "Earnings",
        "keywords": [
            "company beats estimates",
            "revenue beat",
            "earnings beat",
        ]
    },

]



NEGATIVE_CATALYSTS = [

    {
        "penalty": -40,
        "category": "Reverse Split",
        "keywords": [
            "reverse stock split",
            "reverse share split",
            "reverse ads split",
            "reverse split",
        ]
    },


    {
        "penalty": -30,
        "category": "Dilution",
        "keywords": [
            "public offering",
            "registered direct offering",
            "atm offering",
            "share offering",
            "warrant exercise",
        ]
    },


    {
        "penalty": -40,
        "category": "Delisting Risk",
        "keywords": [
            "delisting",
            "nasdaq deficiency",
            "non compliance",
        ]
    },

]



IGNORE_TERMS = [

    "earnings call presentation",
    "earnings call transcript",
    "conference presentation",
    "webinar",
    "analyst says",
    "price target",

]



SECONDARY_PHRASES = [

    "why shares are trading higher",
    "why shares are trading lower",
    "why the stock is trading higher",
    "why the stock is trading lower",
    "why shares are moving",
    "here's why",
    "here is why",
    "stocks moving",
    "top movers",
    "top gainers",
    "after hours movers",
    "premarket movers",

]



PRIMARY_WORDS = [

    "announces",
    "announced",
    "receives",
    "received",
    "granted",
    "awarded",
    "secures",
    "secured",
    "completes",
    "completed",
    "launches",
    "launched",
    "enters",
    "entered",

]



def clean_text(text):

    return (

        text.lower()

        .replace("-", " ")

    )



def is_secondary(text):

    for phrase in SECONDARY_PHRASES:

        if phrase in text:

            return True

    return False



def has_primary_language(text):

    for word in PRIMARY_WORDS:

        if word in text:

            return True

    return False



def reverse_split_numeric(text):

    patterns = [

        r"\d+\s+for\s+\d+\s+reverse\s+split",

        r"\d+\s+for\s+\d+\s+reverse\s+stock",

        r"\d+\s+for\s+\d+\s+reverse\s+ads",

    ]


    for pattern in patterns:

        if re.search(pattern, text):

            return True


    return False



def grade_catalyst(text):


    if not text:

        return (
            0,
            None,
            []
        )



    clean = clean_text(text)



    for term in IGNORE_TERMS:

        if term in clean:

            return (
                0,
                None,
                []
            )



    matched = []



    for catalyst in POSITIVE_CATALYSTS:

        for keyword in catalyst["keywords"]:

            if keyword in clean:

                matched.append(catalyst)

                break



    if not matched:

        return (
            0,
            None,
            []
        )



    matched_scores = sorted(

        [

            x["score"]

            for x in matched

        ],

        reverse=True

    )



    score = matched_scores[0]

    trigger = matched[0]["keywords"][0]

    category = matched[0]["category"]


    reasons = []



    for item in matched:

        reasons.append(

            f"{item['category']} detected"

        )



    # Compound catalyst bonus

    if len(matched) >= 2:


        if matched_scores[1] >= 20:

            score += 8

            reasons.append(

                "Compound catalyst bonus: multiple meaningful events"

            )


        else:

            score += 5



    # Negative catalysts

    for item in NEGATIVE_CATALYSTS:

        for keyword in item["keywords"]:

            if keyword in clean:

                score += item["penalty"]

                reasons.append(

                    "NEGATIVE: "

                    +

                    item["category"]

                )



    if reverse_split_numeric(clean):

        score -= 40

        reasons.append(

            "NEGATIVE: Reverse split detected"

        )



    quality = "B"



    if is_secondary(clean):

        score = 0

        quality = "C"

        reasons.append(

            "Secondary reaction article ignored"

        )


    elif has_primary_language(clean):

        quality = "A"

        reasons.append(

            "Primary company announcement"

        )



    score = max(

        0,

        min(

            40,

            score

        )

    )



    if score >= 30:

        confidence = "HIGH"

    elif score >= 15:

        confidence = "MEDIUM"

    else:

        confidence = "LOW"



    if score == 0:

        return (

            0,

            None,

            reasons

        )



    reasons.insert(

        0,

        f"Category: {category}"

    )


    reasons.insert(

        1,

        f"Quality: {quality}"

    )


    reasons.append(

        f"Confidence: {confidence}"

    )


    return (

        score,

        trigger,

        reasons

    )