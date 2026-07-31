import requests

response =  requests.get("https://www.themoviedb.org/movie")

print(response.status_code)
print(response.text[:3000])