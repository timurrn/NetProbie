def diagnose(data):

    if not data["wifi"]:
        return "WiFi tidak terhubung."

    if data["wifi"] and not data["internet"] and not data["dns"]:
        return "Kemungkinan koneksi ISP atau DNS bermasalah."

    if data["wifi"] and data["internet"] and not data["dns"]:
        return "DNS bermasalah."

    return "✅ Jaringan normal."