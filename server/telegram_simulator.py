import requests

url = "http://127.0.0.1:5000/webhook"

payload = {
    "message": {
        "text": "/status",
        "chat": {
            "id": 1295238929
        }
    }
}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.json())