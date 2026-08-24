from flask import Flask, request, jsonify
from telegram_helper import send_message, MAIN_MENU
from diagnosis import diagnose
from state_manager import is_state_changed
from config import CHAT_ID
from datetime import datetime
from message_formatter import format_status
from database import init_db
from database import migrate_db
from database import save_report_db
from database import get_last_report_db
from database import get_history
from message_formatter import format_history
from message_formatter import format_current_status, format_setup_info
from report_builder import build_report
from message_formatter import format_guidance

app = Flask(__name__)


@app.route("/")
def home():
    return "NetProbie API is running!"

@app.route("/api/v1/report", methods=["POST"])
def report():

    data = request.get_json()
    
    required_fields = [
            "device",
            "network",
            "ip",
            "wifi",
            "rssi",
            "internet", 
            "dns",
            "latency",
            "packet_loss"
            ]
    for field in required_fields:
            if field not in data:
                return jsonify({
                "status": "error",
                "message": f"Missing field: {field}"
                }), 400
                
    device = data["device"]
    network = data["network"]
    ip = data["ip"]
    wifi = data ["wifi"]
    rssi = data["rssi"]
    internet = data ["internet"]
    dns = data["dns"]
        
    result = diagnose(data)
    print("===== DIAGNOSIS =====")
    print(result)
    print("=====================")

    report = build_report(data, result)
    
    print("===== REPORT =====")
    print(report)
    print("==================")
    
    save_report_db(report)
    print("Report saved to database.")


    message = format_status(report)
    
    if is_state_changed(report):
        send_message(CHAT_ID, message)
    

    
    
    print("===== DATA MASUK =====")
    print(data)
    print("======================")

    return jsonify({
        "status": "success",
        "message": "Data received"
    }), 200

@app.route("/webhook", methods=["POST"])
def webhook():

    print("Webhook dipanggil!")

    data = request.get_json()

    command = data["message"]["text"]
    chat_id = data["message"]["chat"]["id"]

    print(f"Command : {command}")
    print(f"Chat ID : {chat_id}")
    
    if command == "/start":

        message = """🤖 NETPROBIE

            Welcome to NetProbie!

            Your network diagnostic probe is ready.

            Choose an option below to monitor your network."""

        send_message(
            chat_id,
            message,
            MAIN_MENU
        )

    elif command in ["/status", "📊 Current Status"]:

        report = get_last_report_db()

        if report is None:

            send_message(
                chat_id,
                "📭 Belum ada report yang diterima."
            )

        else:

            message = format_current_status(report)

            send_message(
                chat_id,
                message
            )

    elif command in ["/history", "📜 History"]:

        history = get_history(limit=5)

        message = format_history(history)

        send_message(
            chat_id,
            message
        )
    
    elif command in ["/setup", "⚙️ Setup Information"]:

        report = get_last_report_db()

        if report is None:

            send_message(
                chat_id,
                "📭 Belum ada report yang tersimpan."
            )

        else:

            message = format_setup_info(
                report,
                "192.168.1.11"
            )

            send_message(
                chat_id,
                message
            )

    # elif command == "/guidance":

    #     report = get_last_report_db()

    #     if report is None:

    #         send_message(
    #             chat_id,
    #             "📭 Belum ada report yang tersimpan."
    #         )

    #     else:

    #         message = format_guidance(report)

    #         send_message(
    #             chat_id,
    #             message
    #         )

    # elif command == "/help":

    #     print("User meminta bantuan.")

    else:

        print("Command tidak dikenal.")

    return jsonify({
        "status": "received"
    }), 200

if __name__ == "__main__":
    init_db()
    migrate_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
    