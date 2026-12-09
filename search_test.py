# Ein kleines Testskript, um zu testen ob der Whoosh Index funktioniert
# Angelehnt an den 05_search.py von der Vorlesung
from whoosh import index
from whoosh.qparser import QueryParser

ix = index.open_dir("indexdir") # Index aus dem ordner öffnen

with ix.searcher() as searcher:
    # Seiten mit den Wörtern "Web" und "Server" finden
    query = QueryParser("content", ix.schema).parse("web server")
    results = searcher.search(query)

    # URL und Titel der Treffer ausgeben
    for r in results:
        print(r['url'], r['title'])
        