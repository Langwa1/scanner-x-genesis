import requests
import json
import os
import time
from datetime import datetime, timedelta


from config import FINNHUB_API_KEY



CANDLE_URL = "https://finnhub.io/api/v1/stock/candle"


CACHE_FILE = "data/volume_candidates.json"



def get_average_volume(symbol):

    try:

        end = int(
            datetime.now().timestamp()
        )


        start = int(
            (
                datetime.now()
                - timedelta(days=45)
            ).timestamp()
        )


        response = requests.get(
            CANDLE_URL,
            params={
                "symbol": symbol,
                "resolution": "D",
                "from": start,
                "to": end,
                "token": FINNHUB_API_KEY,
            },
            timeout=10,
        )


        response.raise_for_status()


        data = response.json()



        volumes = data.get(
            "v",
            []
        )


        if not volumes:
            return 0



        # Last 30 trading days

        volumes = volumes[-30:]


        average_volume = sum(
            volumes
        ) / len(volumes)



        return int(
            average_volume
        )



    except Exception:

        return 0




def save_candidates(candidates):

    os.makedirs(
        "data",
        exist_ok=True
    )


    with open(
        CACHE_FILE,
        "w"
    ) as f:

        json.dump(
            candidates,
            f,
            indent=4
        )




def run():

    print("\n==============================")
    print(" Scanner X Volume Filter")
    print("==============================\n")



    with open(
        "data/candidates.json",
        "r"
    ) as f:

        candidates = json.load(f)



    volume_candidates = []


    total = len(candidates)



    for index, stock in enumerate(candidates):


        symbol = stock["symbol"]


        average_volume = get_average_volume(
            symbol
        )


        time.sleep(0.15)



        if average_volume >= 100000:


            stock["average_volume"] = average_volume


            volume_candidates.append(
                stock
            )


            print(
                f"PASS: {symbol} "
                f"Avg Volume: {average_volume:,}"
            )



        if index % 25 == 0:

            print(
                f"Progress {index}/{total}"
            )



    save_candidates(
        volume_candidates
    )



    print("\n==============================")

    print(
        f"Volume candidates: {len(volume_candidates)}"
    )

    print("==============================")



    return volume_candidates




if __name__ == "__main__":

    run()