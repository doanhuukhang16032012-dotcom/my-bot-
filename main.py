from flask import Flask
import threading
import time

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot dang hoat dong 24/7!"

def run_bot():
    # Dán code bot của bạn vào đây
    while True:
        print("Bot van dang chay...")
        time.sleep(60)

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()
    app.run(host="0.0.0.0", port=10000)
