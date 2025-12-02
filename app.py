# app.py
from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# oddiy in-memory "chat history" (kiyib ketmasin, demo uchun)
CHAT_HISTORY = []

def bot_reply(user_msg):
    # Soddalashtirilgan javob — hohlasang yanada aqlli qilamiz
    if not user_msg.strip():
        return "Iltimos, xabar kiriting."
    return f"Bot: {user_msg[::-1][:200]}  (men xabaringni orqaga o‘qib berdim 😉)"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send():
    data = request.get_json() or {}
    user = data.get("user", "Foydalanuvchi")
    msg = data.get("message", "")
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

    # saqlash (faqat demo)
    CHAT_HISTORY.append({"user": user, "message": msg, "time": timestamp})

    reply = bot_reply(msg)
    CHAT_HISTORY.append({"user": "Bot", "message": reply, "time": timestamp})
    return jsonify({"ok": True, "reply": reply, "time": timestamp})

@app.route("/history", methods=["GET"])
def history():
    # oxirgi 50 xabarni qaytaradi
    return jsonify(CHAT_HISTORY[-50:])

if __name__ == "__main__":
    # Render-da gunicorn ishlatamiz, lokal uchun dev server:
    app.run(host="0.0.0.0", port=5000, debug=True)
