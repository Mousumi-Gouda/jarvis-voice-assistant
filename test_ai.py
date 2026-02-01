import requests

response = requests.post(
    "http://127.0.0.1:1234/v1/chat/completions",
    headers={"Content-Type": "application/json"},
    json={
        "model": "phi-3-mini-4k-instruct",
        "messages": [
            {"role": "user", "content": "Say hello in one sentence"}
        ],
        "stream": False
    }
)

print(response.status_code)
print(response.text)
