import requests 
from bs4 import BeautifulSoup 
from lxml import etree

response = requests.get("https://books.toscrape.com/")
soup=BeautifulSoup(response.text, "lxml")

dom = etree.HTML(str(soup))

test = dom.xpath('//ul[@class="nav nav-list"]//li//a')

for t in test :
    print(t.text.strip())