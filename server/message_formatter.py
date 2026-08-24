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
        return "📜 No history available yet."

    message = "📜 NETPROBIE HISTORY\n\n"

    for i, report in enumerate(history, start=1):

        status_icon = {
            "OK": "🟢",
            "WARNING": "🟡",
            "CRITICAL": "🔴"
        }.get(report["status"], "⚪")

        message += (
            f"{i}. {status_icon} {report['status']}\n"
            f"   {report['timestamp']}\n"
            f"   Latency: {report.get('latency', '-')} ms\n"
            f"   Packet Loss: {report.get('packet_loss', '-')}%\n"
            f"   {report['code']}\n"
            f"   {report['diagnosis']}\n\n"
        )

    return message.strip()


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

def format_current_status(report):

    if report is None:
        return "📊 No report available yet."

    status_icon = {
        "OK": "🟢",
        "WARNING": "🟡",
        "CRITICAL": "🔴"
    }.get(report["status"], "⚪")

    wifi_status = "OK" if report["wifi"] else "FAILED"
    internet_status = "OK" if report["internet"] else "FAILED"
    dns_status = "OK" if report["dns"] else "FAILED"

    message = f"""
📊 NETPROBIE STATUS

Device
{report["device"]}

Network
{report["network"]}

Status
{status_icon} {report["status"]}

WiFi
{wifi_status}
RSSI: {report["rssi"]} dBm

Internet
{internet_status}

DNS
{dns_status}

Latency
{report.get("latency", "-")} ms

Packet Loss
{report.get("packet_loss", "-")}%

IP
{report["ip"]}

Last Check
{report["timestamp"]}
"""

    return message.strip() 

def format_history(history):

    if not history:
        return "📜 No history available yet."

    message = "📜 NETPROBIE HISTORY\n\n"

    for i, report in enumerate(history, start=1):

        status_icon = {
            "OK": "🟢",
            "WARNING": "🟡",
            "CRITICAL": "🔴"
        }.get(report["status"], "⚪")

        message += (
            f"{i}. {status_icon} {report['status']}\n"
            f"   {report['timestamp']}\n"
            f"   {report['code']}\n"
            f"   {report['diagnosis']}\n\n"
        )

    return message.strip()

def format_setup_info(report, server_ip):

    if report is None:
        return "⚙️ Belum ada informasi setup."

    return f"""⚙️ NETPROBIE SETUP

Device
{report["device"]}

WiFi
{report["network"]}

ESP32 IP
{report["ip"]}

Flask Server
{server_ip}:5000

Setup Page
http://{report["ip"]}"""