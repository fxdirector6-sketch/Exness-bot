from flask import Flask
import os, threading, time

app = Flask(__name__)
running = False

def bot_loop():
    global running
    while running:
        print("BOT RUNNING - waiting for signal...")
        time.sleep(60)

@app.route("/")
def home():
    status = "ON 🟢" if running else "OFF 🔴"
    return f"""
    <h1>Exness Bot</h1>
    <h2>Status: {status}</h2>
    <a href='/start'><button style='font-size:28px;padding:10px'>START</button></a>
    <a href='/stop'><button style='font-size:28px;padding:10px'>STOP</button></a>
    <p>Account: Cent | Balance: $10 | Lot: 0.01 | Pair: EURUSD</p>
    """

@app.route("/start")
def start():
    global running
    if not running:
        running = True
        threading.Thread(target=bot_loop, daemon=True).start()
    return home()

@app.route("/stop")
def stop():
    global running
    running = False
    return home()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
