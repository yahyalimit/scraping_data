import requests 
from bs4 import BeautifulSoup 
from lxml import etree

response = requests.get("https://books.toscrape.com/")
soup=BeautifulSoup(response.text, "lxml")



data = soup.find("ol" , class_= "row").find_all("li")

for item in data :
    
    print("----------------------")

    print("title:")
    print(item.find("h3").find("a")["title"])

    print("link:")
    print(item.find("h3").find("a")["href"])

    print("image link:")
    print(item.find("img")["src"])

#get text content

#print("price:")
#print(item.find("p",class_="price_color").text)