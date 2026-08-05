    print(response2.url)

    with open("debug.html", "w", encoding="utf8") as f:
        f.write(response2.text)