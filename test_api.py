import requests

url = 'http://127.0.0.1:5000/predict'

data = {
    "Make_num": 3,
    "Engine_Size_L": 2.5
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)

try:
    print("Prediction:", response.json())
except Exception as e:
    print("Error while decoding JSON:", e)
    print("Raw Response:", response.text)
