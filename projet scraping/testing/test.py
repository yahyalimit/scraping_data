import requests 
from bs4 import BeautifulSoup 

response = requests.get("https://www.themoviedb.org/")

#print(response.text)
soup = BeautifulSoup(response.text, "lxml")

print(soup.find("div"))
#print(soup.find_all("div"))