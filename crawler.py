# Ich habe aus den Beispielen: "01_get_page.py, 02_bs.py, 03_crwl.py und 04_whooshdemo.py" 
# Mir Inspiration gesammelt und auch Abschnitte übernommen.

import os 
import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin

from whoosh.index import create_in
from whoosh.fields import *


# Anlegen von Variablen 
# bei der Start URl habe ich http genommen, da https nicht unterstützt wird, dort hat claude mir gezeigt, weil ich dort Probleme hatte 
start_url = "http://info.cern.ch/hypertext/WWW/TheProject.html" # Startseite des ersten Webservers der Welt
root = "http://info.cern.ch/" # nur Seiten auf diesem Server crawlen 
agenda = [start_url] # Seiten die noch besucht werden müssen
visited = [] # schon besuchte Seiten
max_pages = 100 # Maximale Anzahl der Seiten sonst würde es zu lange laufen

# whoosh Index erstellen
schema = Schema(url=ID(stored=True), title=TEXT(stored=True), content=TEXT(stored=True))

os.makedirs("indexdir", exist_ok=True)  # Ordner anlegen, falls er fehlt
ix = create_in("indexdir", schema)      # neuen Index in diesem Ordner erstellen
writer = ix.writer()                    # Writer, mit dem Seiten hinzugefügt werden

# Schleife läuft, bis alle Seiten besucht wurden oder die maximale Anzahl erreicht wurde
while agenda and len(visited) < max_pages: # Die Schleife ist angelehnt an 03_crwl.py
    url = agenda.pop()
    visited.append(url)

    try: # Seiten laden, und bei Fehlern wird mit der nächsten weitergemacht 
        r = requests.get(url, headers={"User-Agent": "AIWebPageCheck/1.0"}, timeout=15, )
    except requests.exceptions.RequestException:        
        print("Fehler beim Abrufen der Seite:", url)
        continue

    # Nur die Seiten mit dem Status 200 werden verarbeitet
    print("Get", r.status_code, r.url)
    if r.status_code != 200:
        continue

    # Nur die HTML Seiten werden verarbeitet, der rest wird übersprungen 
    content_type = r.headers.get("Content-Type", "")              
    if "text/html" not in content_type:
        print("Kein HTML Inhalt, Content-Type:", content_type)
        continue

    # Seite auslesen und die Titel speichern, falls kein Titel vorhanden ist, wird "kein Titel" gespeichert
    soup = BeautifulSoup(r.content, "html.parser")
    if soup.title is None:
        title = "kein Titel" 
    else:
        title = soup.title.string
    print("Title:", title)

    # Den Text von der Seite in den Index schreiben
    text = soup.get_text() 
    writer.add_document(url=url, title=title, content=text) # Seite in den Index schreiben
    

    # Alle Links durchgehen
    for link in soup.select("a[href]"):
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        
        # Nur der gleiche Server und noch nicht besucht und noch nicht auf der Agenda
        if (target.startswith(root) and target not in visited and target not in agenda):
            agenda.append(target) # Neue Seite auf die To do Liste
            print("Found ", target)

writer.commit() # alles am Ende speichern
print("Fertig,", len(visited), "Seiten gecrawlt")