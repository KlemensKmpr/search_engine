# Startseite mit Suchformular und Ergebnisseite mit den Treffern aus dem Whoosh Index
# Der Aufbau ist angelehnt an 08_reverseapp.py und 05_search.py aus der Vorlesung
from flask import Flask, request, render_template
from whoosh import index 
from whoosh.qparser import MultifieldParser

app = Flask(__name__)

# Startseite mit dem Suchformular
@app.route("/")
def start():
    return render_template("start.html")

# Ergebnisseite mit den Treffern aus dem Whoosh Index
@app.route("/search")
def search():
    q = request.args.get("q", "") # Suchbegriff aus der URL rausholen
    
    hits = [] # leere Liste für die Suchergebnisse 

    # Nur suchen wenn etwas eingegeben wurde
    if q != "":
        ix = index.open_dir("indexdir") # Index öffnen
        with ix.searcher() as searcher:
            # Suchmaschinen Extra 
            query = MultifieldParser(["title", "content"], ix.schema, fieldboosts={"title": 2.0}).parse(q)  # Titel und Text durchsuchen, Titel zählt doppelt / fieldboosts wurde mir durch claude empfohlen
            results = searcher.search(query, limit = None) # Suche durchführen und es werden wirklich alle Ergebnisse angezeigt
            
            # URL, Titel und Textausschnitte jedes Treffers in die Liste packen
            for r in results:
                hits.append({"url": r["url"], "title": r["title"], "teaser": r.highlights("content")})
    return render_template("results.html", query=q, hits=hits) # Suchbegriff und Ergebnisse an die results.html übergeben

# Server starten, wenn man "python app.py" ausführt
if __name__ == "__main__":
    app.run(debug=True)