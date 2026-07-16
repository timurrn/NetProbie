from flask import Flask, request, jsonify
from telegram_helper import send_message
from diagnosis import diagnose
from state_manager import is_state_changed

app = Flask(__name__)

@app.route("/")
def home():
    return "NetProbie API is running!"

@app.route("/api/v1/report", methods=["POST"])
def report():

    data = request.get_json()
    device = data["device"]
    wifi = data ["wifi"]
    rssi = data["rssi"]
    internet = data ["internet"]
    dns = data["dns"]
        
    result = diagnose(data)

    message = f"""
        📡 NetProbie Report

        📟 Device : {device}

        📶 RSSI : {rssi} dBm

        🟢 Status :
        {result["status"]}

        🧠 Diagnosis :
        {result["diagnosis"]}

        💡 Rekomendasi :
        {result["recommendation"]}
        """    
    if is_state_changed(result):
    send_message(message)
    
    required_fields = [
        "device",
        "wifi",
        "rssi",
        "internet",
        "dns"
        ]

    for field in required_fields:
        if field not in data:
            return jsonify({
            "status": "error",
            "message": f"Missing field: {field}"
            }), 400
    
    print("===== DATA MASUK =====")
    print(data)
    print("======================")

    return jsonify({
        "status": "success",
        "message": "Data received"
    }), 200

if __name__ == "__main__":
    app.run(debug=True)