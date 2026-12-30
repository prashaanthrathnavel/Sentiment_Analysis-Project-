import requests

response = requests.post(
    "http://127.0.0.1:5000/predict",
    json={"reviews": "bad terrible product"}
)

print(response.status_code)  #200 means it worked
print(response.json()) #{'prediction':'positive'}