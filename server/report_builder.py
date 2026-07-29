from datetime import datetime


def build_report(data, diagnosis):

    return {
        "device": data["device"],
        "wifi": data["wifi"],
        "rssi": data["rssi"],
        "internet": data["internet"],
        "dns": data["dns"],

        "status": diagnosis["status"],
        "code": diagnosis["code"],
        "diagnosis": diagnosis["diagnosis"],
        "recommendation": diagnosis["recommendation"],

        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }