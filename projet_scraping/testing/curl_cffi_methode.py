import requests 
from bs4 import BeautifulSoup 
from lxml import etree

response = requests.get("https://www.gridratings.com/show/game-of-thrones-tt0944947")
soup=BeautifulSoup(response.text, "lxml")



tableR = soup.find("thead" )
tableC = soup.find("tbody" )


row_Saison = tableR.find_all("th", class_="px-1")
nombre_saisons = len(row_Saison) - 1
print(f"Nbr of saisons  {nombre_saisons}")

# row =len(tableR.find_all("th", class_= "px-1"))

# print(f"numbre of saison : {row-1}")
#print(column-1)

num_episode = {f"S{i}": 0 for i in range(1, nombre_saisons + 1)}


# s1=0
# s2=0
# s3=0
# s4=0

rows = tableC.find_all("tr")

for tr in rows[:-1]:
   
    
    tds = tr.find_all("td")

    
    for idx , td in enumerate (tds[1:],start=1):
        
        button = td.find("button")

        if button:
            cle_saison = f"S{idx}"
            
            match cle_saison:
                case str() if cle_saison in num_episode:
                    num_episode[cle_saison] += 1
                case _:
                    pass
      


print(f"Num episode par saison :{num_episode}")
 

