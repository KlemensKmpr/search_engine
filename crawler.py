import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin

# Anlegen von Variablen 
start_url = "http://info.cern.ch/hypertext/WWW/TheProject.html"
root = "http://info.cern.ch/"
agenda = [start_url]
visited = []
max_pages = 100 # Maximale Anzahl der Seiten sonst würde es zu lange laufen

while agenda and len(visited) < max_pages: # Die Schleife ist angelehnt an 03_crwl.py
    url = agenda.pop()
    visited.append(url)

    try:
        # Get the page
        r = requests.get(url, headers={"User-Agent": "AIWebPageCheck/1.0"}, timeout=15, )
    except requests.exceptions.RequestException:        
        print("Fehler beim Abrufen der Seite:", url)
        continue

    # Check the status code and skip if not 200 OK
    print("Get", r.status_code, r.url)
    if r.status_code != 200:
        continue

    
    # Nur HTML Inhalte verarbeiten, alles andere wird übersrungen
    content_type = r.headers.get("Content-Type", "")              
    if "text/html" not in content_type:
        print("Kein HTML Inhalt, Content-Type:", content_type)
        continue
    # Seite auslesen und die Titel aussgeben
    soup = BeautifulSoup(r.content, "html.parser")
    if soup.title is None:
        print("Kein Titel auf der Seite:", url)
    else:
        print("Titel:", soup.title.string)

    # Alle Links durchgehen
    for link in soup.select("a[href]"):

        # Get the absolute URL of the link, and remove any fragment (the part after #)
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        
        # Nur der gleiche Server und noch nicht beushct und noch nicht auf der Agenda
        if (target.startswith(root) and target not in visited and target not in agenda):
            agenda.append(target) # Neue Seite aud die To do Liste
            print("Found ", target)


