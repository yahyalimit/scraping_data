import requests 

from bs4 import BeautifulSoup 

response = requests.get("https://books.toscrape.com/")

#print(response.text)
soup = BeautifulSoup(response.text, "lxml")

test =soup.select_one('.side_categories')

test1 =soup.select_one(".nav-list li a")

print(test)
print(test1)