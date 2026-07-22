import requests 
from bs4 import BeautifulSoup 
from lxml import etree

response = requests.get("https://www.gridratings.com/top")
soup=BeautifulSoup(response.text, "lxml")

resultat ={"title" : [], "rating":[],"image link":[],"annee":[],"genre":[], "numbre of saison":[],"rating":[],"numbre of episode":[]}

data = soup.find_all("a" , class_="group")

for item in data :
    
    print("----------------------")

    print(f"title : {item.find("div", class_="truncate").text}\n")

    print(f"rating : {item.find("div", class_="absolute").text}\n")
    link = item["href"]
    print(f"link : {link} \n")

    print(f"image link : {item.find("img")["src"]}\n")

#    part of genre , year
    response = requests.get(f"https://www.gridratings.com/{link}")

    soup2=BeautifulSoup(response.text, "lxml")
    data2 = soup2.find_all("div",  class_="text-left")
    
    

    for item2 in data2 :
        
        print(f"annee : {item2.find("p",class_="text-text-muted").text}\n")
        
        genrelist = item2.find_all("span", class_="rounded-md")
        #for span in genrelist : print(f"genre : {span.text.strip()}",end="")
        genre = [span.text.strip() for span in genrelist ] 
        print(f"genre : {', '.join(genre)}")

       

    #count saison and episode
    tableR = soup2.find("thead" )
    tableC = soup2.find("tbody" )
    if tableR is not None:
        row_Saison = tableR.find_all("th", class_="px-1")
        nombre_saisons = len(row_Saison) - 1
        print(f"nbr f saison : {nombre_saisons}")


# declare dic of num episode
    num_episode = {f"S{i}": 0 for i in range(1, nombre_saisons + 1)}


# count nbr episode
    if tableC is not None:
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
    




        
   

    resultat["title"].append(item.find("div", class_="truncate").text)
    resultat["rating"].append(item.find("div", class_="absolute").text)
    resultat["image link"].append(item.find("img")["src"])
    resultat["annee"].append(item2.find("p",class_="text-text-muted").text)
    resultat["genre"].append(genre)
    resultat["numbre of saison"].append(nombre_saisons)
    resultat["numbre of episode"].append(num_episode)


import pandas as pd 

df = pd.DataFrame.from_dict(resultat, orient='index').transpose()
df.to_csv("data_serier1.csv", index=False)
print("salit")





















































    #print(f"genre : {item.find_all("span", class_="rounded-md")}\n")
    #link = item["href"]
    #print(f"link : {link} \n")

    #print(f"image link : {item.find("img")["src"]}")




    #anne= item("p", class_="text-text-muted")
    #if len(anne) > 0:
       # print("------------------")
        
        #print(f"annee : {anne[0].text.strip()}\n")




      
        #span_genre =item.find_all("span", class_="rounded-md")
         #   genre = (",".join([span.text.strip() for span in span_genre]))
          #  print(f"genre : {genre}\n")
         