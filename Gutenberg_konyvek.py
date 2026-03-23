import requests
import csv

url = "https://gutendex.com/books/?languages=hu"
oldal = 1

with open("talalatok.csv", "w", newline="", encoding="utf-8") as fajl:
    iro = csv.writer(fajl)
    iro.writerow(["title", "authors", "summaries", "page"])

    while url and oldal <= 4:
        adat = requests.get(url).json()

        for book in adat["results"]:
            title = book.get("title", "")
            authors = ", ".join([a.get("name", "") for a in book.get("authors", [])])
            summaries = "\n".join(book.get("summaries", []))

            iro.writerow([title, authors, summaries, oldal])

        url = adat.get("next")
        oldal = oldal + 1

print("Kesz")
