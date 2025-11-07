import requests
from flask import Flask, request
import threading
import time 

app = Flask(__name__)
second_part = None
url = "https://msk14ncm-5000.euw.devtunnels.ms/webhook"

@app.route('/webhook', methods=['POST'])
def webhook():
    global second_part
    data = request.get_json()
    second_part = data.get("part2")
    print(f"Ikkinchi qism {second_part}")
    return {"status": "ok"}

def run_flask():
    app.run(port=5000)

if __name__ == "__main__":


    """
    threading bilan ishlangan sababi 2 qismni kutib olish uchun sleep berilgan 1 sekund Flask server build bo'lishi uchun 
    """

    threading.Thread(target=run_flask, daemon=True).start()
    time.sleep(1)

    post_url = "https://test.icorp.uz/interview.php"
    payload = {
        "msg": "hello",
        "url": url
    }
    response = requests.post(post_url, json=payload)
    data = response.json()
    part1 = data.get("part1")

    print(f"1-{part1}")
    print()

    for _ in range(10):
        if second_part:
            break
        time.sleep(1)

    if not second_part:
        print("Ikkinchi qism kemadi")
        exit()

    full_code = f"{part1}{second_part}"
    print("full_code ", full_code)
    print()

    get_response = requests.get(post_url, params={"code": full_code})
    final_message = get_response.text

    print(f"final_message {final_message}")
    print(f"full_code {full_code}")
