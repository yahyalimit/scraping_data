import requests

response =  requests.get("link")

print(response.status_code)
print(response.text[:3000])