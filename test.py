import requests

tests = [
    "I sent 3000 to a wrong number",
    "Payment failed but balance deducted",
    "Someone called asking my OTP",
    "Please refund my last transaction",
    "App crashed when I opened it"
]

for i, msg in enumerate(tests, start=1):
    response = requests.post(
        "http://localhost:8000/sort-ticket",
        json={
            "ticket_id": f"T{i}",
            "message": msg
        }
    )

    print(response.json())