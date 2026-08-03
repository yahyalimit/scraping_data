import requests
from bs4 import BeautifulSoup

session = requests.Session()

headers = {
    "User-Agent": "Mozilla/5.0",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://www.themoviedb.org/movie",
    "Accept-Language": "en-US,en;q=0.9",
}

session.get("https://www.themoviedb.org/movie", headers=headers)

url = "https://www.themoviedb.org/discover/movie/items"

data = {
    "page": 1,
    "sort_by": "popularity.desc",
    "show_me": "everything",
    "include_adult": "false",
    "include_softcore": "false",
}

resultat ={"title" : [],"image link":[],"year":[], "page_link":[], "genre":[], "time":[],"overview":[]}

for page in range(10):
    data["page"] = page

    response = session.post(url, headers=headers, data=data)

    soup = BeautifulSoup(response.text, "lxml")



    cards = soup.select("div[data-object-id]")

    print(f"\n===== PAGE {page} =====")

    for card in cards:

        title = card.select_one("h2")

        if title is None:
            continue
        
        date = card.select_one("span.release_date")
        img = card.select_one("img.poster")
        link = card.select_one("a[href^='/movie/']")


        print("Title :", title.text.strip())
        print("Date  :", date.text.strip())
        print("Image :", img["src"])
        print("Link  :", "https://www.themoviedb.org" + link["href"])
        

        response2 = session.get("https://www.themoviedb.org" + link["href"], headers=headers)
        
        soup2 = BeautifulSoup(response2.text, "lxml")
        
        genre = ", ".join(g.text.strip()for g in soup2.select("span.genres a"))

        print("Genre :", genre)

        time = soup2.select_one("span.runtime")
        runtime = time.text.strip() if time else "N/A"

        overview =  soup2.select_one("div.overview p")

        print("time :", runtime)
        
        print("overview :", overview.text.strip())

        
        print("-" * 40)





        resultat["title"].append(title.text.strip())
        resultat["year"].append(date.text.strip())
        resultat["image link"].append(img["src"])
        resultat["page_link"].append(link["href"])
        resultat["genre"].append(genre)
        resultat["time"].append(runtime)
        resultat["overview"].append(overview.text.strip())


import pandas as pd 

df = pd.DataFrame.from_dict(resultat, orient='index').transpose()
df.to_csv("movies1.csv", index=False)
print("salit")

