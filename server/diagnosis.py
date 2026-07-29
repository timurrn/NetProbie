def diagnose(data):

    if not data["wifi"]:
        return {
                "status": "CRITICAL",
                "code" : "WIFI_DISCONNECTED",
                "diagnosis": "ESP32 tidak terhubung ke WiFi",
                "recommendation": "Periksa koneksi, SSID, dan password WiFi"
            }
    if not data["internet"] and not data["dns"]:
        return {
            "status": "WARNING",
            "code" : "NO_INET",
            "diagnosis": "Internet tidak dapat diakses.",
            "recommendation": "Periksa gateway atau koneksi ISP."
        }

    if data["internet"] and not data["dns"]:
        return {
            "status": "WARNING",
            "code" : "DNS_FAILURE",
            "diagnosis": "DNS gagal melakukan resolusi.",
            "recommendation": "Periksa DNS server."
        }

    if data["rssi"] < -80:
        return {
            "status": "WARNING",
            "code" : "LOW_SIGNAL",
            "diagnosis": "Sinyal WiFi lemah.",
            "recommendation": "Dekatkan perangkat ke Access Point."
        }

    return {
        "status": "OK",
        "code" : "NORMAL",
        "diagnosis": "Jaringan berjalan normal.",
        "recommendation": "-"
    }    
