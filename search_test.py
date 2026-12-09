from whoosh import index

ix = index.open_dir("indexdir") 

# Retrieving data
from whoosh.qparser import QueryParser
with ix.searcher() as searcher:
    # Seiten mit den Wörtern "Web" und "Serber" finden
    query = QueryParser("content", ix.schema).parse("web server")
    results = searcher.search(query)

    # print all results
    for r in results:
        print(r['url'], r['title'])
        