from notifier import send_email


def run_test():

    subject = "Scanner X TEST ALERT"

    body = """
SCANNER X CATALYST ALERT

Ticker:
TEST

Catalyst:
FDA / Regulatory

Catalyst Score:
35/40

Freshness:
10/10 - Breaking catalyst (<10 min)

Quality:
A

Confidence:
HIGH

Headline:
Scanner X notification integration test.

This is only a test.
"""

    send_email(
        subject,
        body
    )


if __name__ == "__main__":

    run_test()