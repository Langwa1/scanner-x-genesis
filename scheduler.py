import time
from datetime import datetime

from news_scanner import run_scanner


SCAN_INTERVAL = 600  # 10 minutes



def run_scheduler():

    print("==============================")
    print(" Scanner X Scheduler Started")
    print("==============================")

    print(
        "Target interval:",
        SCAN_INTERVAL / 60,
        "minutes"
    )


    while True:

        start_time = time.time()


        print("\n==============================")
        print(
            "Starting scan:",
            datetime.now()
        )
        print("==============================")


        try:

            run_scanner()


        except Exception as e:

            print(
                "Scanner error:",
                e
            )


        elapsed = time.time() - start_time


        wait_time = SCAN_INTERVAL - elapsed


        if wait_time > 0:

            print(
                "Scan completed in:",
                round(elapsed / 60, 2),
                "minutes"
            )

            print(
                "Next scan in:",
                round(wait_time / 60, 2),
                "minutes"
            )


            time.sleep(
                wait_time
            )


        else:

            print(
                "Scan exceeded 10 minute interval."
            )

            print(
                "Restarting immediately."
            )



if __name__ == "__main__":

    run_scheduler()