def diagnose(data):

    if not data["wifi"]:
        return {
                "status": "CRITICAL",
                "diagnosis": "ESP32 tidak terhubung ke WiFi",
                "recommendation": "Periksa koneksi, SSID, dan password WiFi"
            }
    if not data["internet"] and not data["dns"]:
        return {
            "status": "WARNING",
            "diagnosis": "Internet tidak dapat diakses.",
            "recommendation": "Periksa gateway atau koneksi ISP."
        }

    if data["internet"] and not data["dns"]:
        return {
            "status": "WARNING",
            "diagnosis": "DNS gagal melakukan resolusi.",
            "recommendation": "Periksa DNS server."
        }

    if data["rssi"] < -80:
        return {
            "status": "WARNING",
            "diagnosis": "Sinyal WiFi lemah.",
            "recommendation": "Dekatkan perangkat ke Access Point."
        }

    return {
        "status": "OK",
        "diagnosis": "Jaringan berjalan normal.",
        "recommendation": "-"
    }    
