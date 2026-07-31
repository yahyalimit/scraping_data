import requests
from bs4 import BeautifulSoup

session = requests.Session()

headers = {
    "User-Agent": "Mozilla/5.0",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://www.themoviedb.org/movie",
}

session.get("https://www.themoviedb.org/movie", headers=headers)

url = "https://www.themoviedb.org/discover/movie/items"

data = {
    "sort_by": "popularity.desc",
    "show_me": "everything",
    "include_adult": "false",
    "include_softcore": "false",
    "vote_average.gte": "0",
    "vote_average.lte": "10",
    "vote_count.gte": "0",
    "with_runtime.gte": "0",
    "with_runtime.lte": "400",
    "certification_country": "MA",
    "watch_region": "MA",
}

for page in range(10):
    data["page"] = page

    response = session.post(url, headers=headers, data=data)
    soup = BeautifulSoup(response.text, "lxml")

    titles = soup.select("h2.font-semibold")

    print(f"\n===== PAGE {page} =====")

    for t in titles:
        print(t.text.strip())