from openai import OpenAI
from config import OPENAI_API_KEY
import json


client = OpenAI(api_key=OPENAI_API_KEY)


def analyze_catalyst(headline, summary=""):
    """
    Analyze a stock news catalyst using AI.
    Returns a grade and reasoning.
    """

    prompt = f"""
You are Scanner X, an aggressive low-float momentum stock analyst.

Analyze this news catalyst.

Headline:
{headline}

Summary:
{summary}

Score it for a potential explosive stock move.

Consider:
- Is this a real market-moving catalyst?
- FDA approval / clinical results
- contracts
- partnerships
- acquisitions
- patents
- earnings surprises
- government deals
- commercial launches
- how likely traders would react

Ignore:
- generic market news
- opinion pieces
- routine announcements

Return ONLY JSON:

{{
"grade": "A+ / A / A- / B / Reject",
"score": 0-100,
"reason": "short explanation",
"expected_move": "low/moderate/high"
}}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "You are an expert momentum stock catalyst analyst."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = response.choices[0].message.content

    try:
        return json.loads(result)
    except:
        return {
            "grade": "Reject",
            "score": 0,
            "reason": "AI response parsing failed",
            "expected_move": "unknown"
        }
print("AI catalyst module loaded")        