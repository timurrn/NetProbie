import requests

url = "http://127.0.0.1:5000/api/v1/report"

payload = {
    "device": "NetProbie-01",
    "wifi": True,
    "rssi": -55,
    "internet": False,
    "dns": False
}

response = requests.post(url, json=payload)

print("Status Code :", response.status_code)
print("Response :", response.json())