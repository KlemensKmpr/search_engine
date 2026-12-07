import requests
from bs4 import BeautifulSoup

start_url = "https://info.cern.ch/hypertext/WWW/TheProject.html"

r = requests.get(start_url,headers={"User-Agent": "AIWebPageCheck/1.0"},timeout=15,)
print("Status:", r.status_code)

# Nur HTML Inhalte verarbeitem 
content_type = r.headers.get("Content-Type", "")              
if "text/html" in content_type:
    soup = BeautifulSoup(r.text, "html.parser")  # HTML auslesen 

    print("Titel:", soup.title.string) # Titel ausgeben

    for link in soup.select("a[href]"): #  # Alle Links auf der Seite (wie in 03_crwl.py)
        print("Link:", link["href"])
        
else:
    print("Kein HTML Inhalt, Content-Type:", content_type)