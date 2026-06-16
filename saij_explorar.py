import json, sys, urllib.parse, urllib.request

BASE = "https://www.saij.gob.ar"
FACET_SUMARIO = "Tipo de Documento/Jurisprudencia/Sumario"

def fetch(params):
    url = f"{BASE}/busqueda?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0",
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))

def desglose(query="*:*"):
    params = {
        "r": query, "o": 0, "p": 1,
        "f": f"Total|{FACET_SUMARIO}|Jurisdicción|Tribunal",
        "v": "colapsada",
    }
    data = fetch(params)
    sr = data.get("searchResults", {})
    print(f"TOTAL sumarios (query={query!r}): {sr.get('totalSearchResults', 0)}\n")
    for cat in sr.get("categoriesResultList", []):
        hijos = cat.get("facetChildren", [])
        if not hijos:
            continue
        print(f"== {cat.get('facetName','')} ==")
        filas = sorted(
            ((c.get("facetName",""), int(c.get("facetHits",0))) for c in hijos),
            key=lambda x: -x[1],
        )
        for nombre, hits in filas:
            print(f"  {hits:>8}  {nombre}")
        print()

if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "*:*"
    desglose(q)
