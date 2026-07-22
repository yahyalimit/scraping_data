*genreimport requests 
from bs4 import BeautifulSoup 
from lxml import etree

response = requests.get("https://www.gridratings.com/top")
soup=BeautifulSoup(response.text, "lxml")

resultat ={"title" : [], "rating":[],"image link":[],"annee":[],"genre":[], "numbre of saison":[],"rating":[]}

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

        #print("genre : ",*genre ,sep=", ")

    #count saison and episode
    tableR = soup2.find("thead" )
    tableC = soup2.find("tbody" )
    if tableR is not None:
        row = len(tableR.find_all("th", class_="px-1"))
        print(f"number of saison : {row-1}")


    # print(f"numbre of saison : {row-1}")


    s1=0
    s2=0
    s3=0
    s4=0

    rows = tableC.find_all("tr")

    for tr in rows[:-1]:
    
        
        tds = tr.find_all("td")

        
        for idx , td in enumerate (tds[1:],start=1):
            
            button = td.find("button")
            
            if button:
                
                if   idx == 1: s1 += 1
                    
                elif idx == 2: s2 += 1
                    
                elif idx == 3: s3 += 1
                    
                elif idx == 4: s4 += 1
                    
    #num_episo=[S1,S2.S3,S4]        
    print(f"S1 : {s1}Ep, S2 : {s2}Ep, S2 :{s3}Ep, S4 : {s4}Ep ")

    resultat["title"].append(item.find("div", class_="truncate").text)
    resultat["rating"].append(item.find("div", class_="absolute").text)
    resultat["image link"].append(item.find("img")["src"])
    resultat["annee"].append(item2.find("p",class_="text-text-muted").text)
    resultat["genre"].append(genre)
#resultat["numbre of saison"].append(num_episo)




import pandas as pd 
df =pd.DataFrame(resultat)
df.to_csv("data_serier.csv")

















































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
         