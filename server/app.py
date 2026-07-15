from flask import Flask, request, jsonify
from telegram_helper import send_message
from diagnosis import diagnose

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
    NetProbie Test Report 
    Device : {device}
    WiFi : {wifi}
    RSSI : {rssi} dBm
    Internet : {internet}
    DNS : {dns}
    Diagnosis awal : {result}
    """
    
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
    })

if __name__ == "__main__":
    app.run(debug=True)