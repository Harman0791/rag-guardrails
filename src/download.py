import requests
from pathlib import Path

TITLES = [
    "Energiewende",
    "Wind power in Germany",
    "Solar power in Germany",
    "Merit order",
    "European Energy Exchange",
    "Nuclear power in Germany",
    "Renewable energy in Germany",
    "Energy in Germany",
    "Electricity sector in Germany",
    "Geothermal power in Germany",
    "German Renewable Energy Sources Act",
    "Federal Network Agency",
    "Offshore wind power",
    "Electricity market",
    "Feed-in tariff",
    "EPEX SPOT",
    "Nord Pool",
    "Levelized cost of electricity",
    "European Union Emissions Trading System",
    "Net metering",
    "Negative pricing",
    "Transmission system operator",
    "Smart grid",
    "Smart meter",
    "TenneT",
    "50Hertz Transmission",
    "Peaking power plant",
    "High-voltage direct current",
    "Synchronous grid of Continental Europe",
    "Grid energy storage",
    "Pumped-storage hydroelectricity",
    "Virtual power plant",
    "Demand response",
    "Base load",
    "Variable renewable energy",
]

URL = "https://en.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "rag-guardrails-demo (harmankaur.btl@gmail.com)"}
OUT = Path("data/docs")
MAX_WORDS = 1200

def download(title):
    params={
        "action": "query",
        "prop": "extracts",
        "explaintext": "1",
        "redirects": "1",
        "format": "json",
        "titles": title,
    }
    response = requests.get(URL, params=params, headers=HEADERS, timeout=30)
    response.raise_for_status()
    data = response.json() 
    pages = data["query"]["pages"] 
    page = list(pages.values())[0] 
    text = page.get("extract","")
    return text

OUT.mkdir(parents=True,exist_ok=True)
for title in TITLES:
    text = download(title)
    if not text:
        print("WARNING: no text for", title)
        continue
    words = text.split()
    short_text = " ".join(words[:MAX_WORDS])

    name = title.replace(" ","_")
    link = "https://en.wikipedia.org/wiki/"+ name

    file_path = OUT / (name + ".txt")
    file_path.write_text(link + "\n" + short_text, encoding="utf-8")
    print("Saved", file_path, len(short_text.split()), "words")