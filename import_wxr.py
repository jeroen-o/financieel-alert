#!/usr/bin/env python3
"""
Vult artikelen/archief.json aan vanuit een WordPress-export (Extra > Exporteren > Berichten).

    python3 import_wxr.py pad/naar/export.xml

Bestaande artikelen met dezelfde link blijven staan. Alleen de standaardbibliotheek.
"""
import html, json, re, sys
import xml.etree.ElementTree as ET
from pathlib import Path

ARCHIEF = Path(__file__).resolve().parent / "artikelen" / "archief.json"
NS = {"content": "http://purl.org/rss/1.0/modules/content/", "wp": "http://wordpress.org/export/1.2/"}


def platte_tekst(s: str) -> str:
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s or "", flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    archief = json.loads(ARCHIEF.read_text()) if ARCHIEF.exists() else []
    bekend = {a["link"] for a in archief}
    nieuw = 0
    for item in ET.parse(sys.argv[1]).getroot().iter("item"):
        if item.findtext("wp:post_type", "", NS) != "post" or item.findtext("wp:status", "", NS) != "publish":
            continue
        pid = item.findtext("wp:post_id", "", NS)
        link = f"https://www.financieel-alert.nl/?p={pid}"
        if link in bekend:
            continue
        tekst = platte_tekst(item.findtext("content:encoded", "", NS))
        zinnen = re.split(r"(?<=[.?!])\s+", tekst)
        cats = [c.text for c in item.findall("category") if c.get("domain") == "category" and c.text]
        archief.append({"id": pid, "kop": platte_tekst(item.findtext("title", "")),
                        "datum": item.findtext("wp:post_date", "", NS)[:10], "link": link,
                        "categorie": cats[0] if cats else "Overig", "lead": " ".join(zinnen[:2]), "trefwoorden": []})
        nieuw += 1
    archief.sort(key=lambda a: a.get("datum", ""), reverse=True)
    ARCHIEF.write_text(json.dumps(archief, ensure_ascii=False, indent=1))
    print(f"{nieuw} artikelen toegevoegd, {len(archief)} in totaal.")


if __name__ == "__main__":
    main()
