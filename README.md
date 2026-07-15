Kafferepet
===========

Kort beskrivning
----------------
Det här lilla projektet innehåller skript för att konvertera och bearbeta ett dataflöde (feed) för "Kafferepet". Verktygen konverterar mellan XML och JSON, bearbetar data och genererar filer i olika format.

Innehåll (viktiga filer)
-------------------------
- `xml-to-json.py` - Skript för att konvertera XML-innehåll till JSON.
- `processFeed.py` - Skript för att bearbeta JSON-feed och generera utdata.
- `feed.json` / `kafferepet.json` - Exempel på JSON-feed som används eller genereras.
- `kafferepet.csv` - CSV-export av bearbetad data.
- `Kafferepet-url.txt` - Textfil med URL(er) relaterade till feedet.
- `output.txt` - Exempel på genererad utdata.

Krav
-----
- Python 3.8 eller senare
- Inga externa beroenden anges i projektet; kontrollera skripten för eventuella imports som kräver extra paket.

Snabbstart
----------
1. Kontrollera att du har Python installerat:

```bash
python3 --version
```

2. Konvertera en XML-fil till JSON (exempel):

```bash
python3 xml-to-json.py input.xml > kafferepet.json
```

3. Bearbeta JSON-feeden och skapa utdata:

```bash
python3 processFeed.py kafferepet.json > output.txt
```
