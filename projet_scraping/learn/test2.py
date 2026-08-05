import requests 

headers = {'user-agent': 'Myscraper/1.0','accept ':'application/json'}

r =requests.get('https://www.themoviedb.org/tv/top-rated', headers = headers)

print(r.text)