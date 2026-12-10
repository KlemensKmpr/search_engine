Suchmaschine AI and the Web, Nummer 2 

Ich habe die kleine Suchmaschine wie empfohlen für die erste Webseite der Welt gebaut, der Crawler besucht alle HTML Seiten auf dem Server. Dabei speichert er URL, Titel und Text in einem Whoosh Index. Über meine Flask Webseite "app.py" kann man dann darin suchen. 

So startet man das Projekt:

    pip install -r requirements.txt
    python crawler.py
    python app.py

Danach im Browser "http://127.0.0.1:5000" öffnen. 
Der Crawler muss zuerst laufen, weil er den Ordner "indexdir" mit dem Index erstellt.

Als Extras habe ich folgendes eingebaut: Dass auch in den Titeln gesucht wird und der Treffer dort doppelt zählt. Auf der Ergebnisseite zeige ich zudem auch die Anzahl der Treffer und es werden die Textausschnitte mit dem Suchwort markiert und es gibt einen Hinweis wenn nichts gefunden wurde. Und ich habe noch das Design verbessert mit CSS. 

Ich habe das Projekt nach Absprache alleine umgesetzt. Als Vorlage habe ich zudem die Beispiele aus der Vorlesung genutzt. Claude habe ich für Verständnisfragen, Strukturierung und bei einzeln Stellen (einzelne Zeilen Code) genutzt. Beispiele dafür sind bei der Ergebnisseite (results.html mit
CSS), beim Schreiben in den Whoosh-Index und beim Suchmaschinen-Extra mit fieldboosts.