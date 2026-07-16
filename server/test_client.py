import requests

url = "http://127.0.0.1:5000/api/v1/report"

payload = {
    "device": "NetProbie-01",
    "wifi": True,
    "rssi": -65,
    "internet": True,
    "dns": True
}

response = requests.post(url, json=payload)

print("Status Code :", response.status_code)
print("Response :", response.json())