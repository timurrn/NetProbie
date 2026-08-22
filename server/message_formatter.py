def format_status(report):

    message = f"""
📡 NetProbie Status

📟 Device :
{report["device"]}

📶 Network : {report["network"]}

🌐 IP : {report["ip"]}

🕒 Last Update :
{report["timestamp"]}

📶 RSSI :
{report["rssi"]} dBm

🟢 Status :
{report["status"]}

🧠 Diagnosis :
{report["diagnosis"]}

💡 Rekomendasi :
{report["recommendation"]}
"""

    return message

def format_history(history):

    if not history:
        return "📭 Belum ada histori."

    message = "📜 Last Reports\n\n"

    for report in history:

        message += (
            f"🕒 {report['timestamp']}\n"
            f"🟢 {report['status']}\n"
            f"{report['diagnosis']}\n"
            "--------------------\n"
        )

    return message

def format_guidance(report):
    GUIDANCE = {
        "NO_INET": {
            "title": "Internet tidak dapat diakses",
            "steps": [
                "Periksa apakah gateway dapat di-ping.",
                "Coba ping 8.8.8.8.",
                "Periksa koneksi WAN router.",
                "Hubungi ISP bila masalah berlanjut."
            ]
        },

        "DNS_FAILURE": {
            "title": "DNS gagal melakukan resolusi",
            "steps": [
                "Coba ping 8.8.8.8.",
                "Coba nslookup google.com.",
                "Periksa konfigurasi DNS.",
                "Gunakan DNS publik untuk pengujian."
            ]
        },

        "LOW_SIGNAL": {
            "title": "Sinyal WiFi lemah",
            "steps": [
                "Dekatkan perangkat ke Access Point.",
                "Kurangi penghalang fisik.",
                "Periksa interferensi kanal WiFi."
            ]
        },

        "WIFI_DISCONNECTED": {
            "title": "ESP32 tidak terhubung ke WiFi",
            "steps": [
                "Periksa SSID dan password.",
                "Pastikan Access Point aktif.",
                "Restart ESP32 bila perlu."
            ]
        }
    }
    code = report["code"]

    if code not in GUIDANCE:
        return "❓ Belum ada panduan untuk diagnosis ini."

    guidance = GUIDANCE[code]

    message = f"""
    💡 NetProbie Guidance

    📌 Diagnosis
    {guidance["title"]}

    🛠 Langkah Troubleshooting
    """

    for i, step in enumerate(guidance["steps"], start=1):
        message += f"\n{i}. {step}"

    return message