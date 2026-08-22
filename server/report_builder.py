from datetime import datetime

def build_report(data, result):

    return {
        "device": data["device"],
        "network": data["network"],
        "ip": data["ip"],

        "wifi": data["wifi"],
        "rssi": data["rssi"],
        "internet": data["internet"],
        "dns": data["dns"],
        "latency": data["latency"],
        "packet_loss":data["packet_loss"],

        "status": result["status"],
        "code": result["code"],
        "diagnosis": result["diagnosis"],
        "recommendation": result["recommendation"],

        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }