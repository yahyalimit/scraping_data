import requests

response =  requests.get("https://www.rottentomatoes.com/")

print(response.status_code)
print(response.text[:4500])