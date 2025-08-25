import os, requests

# Mock: send PR code to backend
with open("example.py", "r") as f:
    code = f.read()

response = requests.post("http://backend:8000/review", json={"code": code})
print(response.json())  
