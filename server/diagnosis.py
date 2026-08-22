def diagnose(data):

    if not data["wifi"]:
        return {
            "status": "CRITICAL",
            "code": "WIFI_DISCONNECTED",
            "diagnosis": "ESP32 tidak terhubung ke WiFi.",
            "recommendation": "Periksa koneksi, SSID, dan password WiFi."
        }

    if not data["internet"] and not data["dns"]:
        return {
            "status": "WARNING",
            "code": "NO_INET",
            "diagnosis": "Internet tidak dapat diakses.",
            "recommendation": "Periksa gateway atau koneksi ISP."
        }

    if data["internet"] and not data["dns"]:
        return {
            "status": "WARNING",
            "code": "DNS_FAILURE",
            "diagnosis": "DNS gagal melakukan resolusi.",
            "recommendation": "Periksa DNS server."
        }

    # Packet loss tinggi
    if data["packet_loss"] > 10:
        return {
            "status": "CRITICAL",
            "code": "HIGH_PACKET_LOSS",
            "diagnosis": "Packet loss sangat tinggi.",
            "recommendation": "Periksa kualitas koneksi WiFi dan router."
        }

    # Packet loss mulai bermasalah
    if data["packet_loss"] > 3:
        return {
            "status": "WARNING",
            "code": "PACKET_LOSS",
            "diagnosis": "Terdapat packet loss pada koneksi.",
            "recommendation": "Periksa kestabilan jaringan dan kualitas sinyal WiFi."
        }

    # Latency tinggi
    if data["latency"] > 200:
        return {
            "status": "WARNING",
            "code": "HIGH_LATENCY",
            "diagnosis": "Latency jaringan tinggi.",
            "recommendation": "Periksa kepadatan jaringan atau kualitas koneksi."
        }

    # Sinyal WiFi lemah
    if data["rssi"] < -80:
        return {
            "status": "WARNING",
            "code": "LOW_SIGNAL",
            "diagnosis": "Sinyal WiFi lemah.",
            "recommendation": "Dekatkan perangkat ke Access Point."
        }

    return {
        "status": "OK",
        "code": "NORMAL",
        "diagnosis": "Jaringan berjalan normal.",
        "recommendation": "-"
    }