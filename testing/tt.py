import requests 
from bs4 import BeautifulSoup 
from lxml import etree

response = requests.get("https://www.gridratings.com/top")
soup=BeautifulSoup(response.text, "lxml")

dom = etree.HTML(str(soup))

test = dom.xpath('//div[@class="min-w-0"]//div')

for t in test :
    print(t.text)