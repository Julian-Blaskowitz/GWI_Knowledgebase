import json
import os

JSON_DATEI = "Ueberschriften.json"
DYNAMISCH_ORDNER = "dynamische_inhalte"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

MARP_HEADER = """---
marp: true
theme: global_css
paginate: true
footer: "<span>Prof. Dr. Henning Ahlf</span><span>Grundlagen der Wirtschaftsinformatik (GWI)</span><span></span>"
---

"""

def baue_3er_folie(kapitel_liste, block_idx, aktives_kap_nr=None, aktives_sub_nr=None):
    """Baut den Folien-Inhalt für den 3er-Block (max. 3 Kapitel pro Folie)."""
    block = kapitel_liste[block_idx * 3 : (block_idx + 1) * 3]
    roemisch = ROMAN[block_idx] if block_idx < len(ROMAN) else str(block_idx + 1)

    zeilen = [
        "<!-- _class: agenda -->",
        f"# Inhalt ({roemisch})\n"
    ]

    for kap in block:
        # Komplettes Hauptkapitel aktiv (großer Balken + Pfeil)
        if aktives_kap_nr == kap["number"] and not aktives_sub_nr:
            zeilen.append(f"> **{kap['number']} {kap['title']}**")
            for sub in kap["subtopics"]:
                zeilen.append(f"> - {sub['number']} {sub['title']}")
        
        # Einzelnes Unterkapitel aktiv (schmaler Balken + Pfeil) oder Kapitel inaktiv
        else:
            zeilen.append(f"**{kap['number']} {kap['title']}**")
            for sub in kap["subtopics"]:
                if aktives_sub_nr == sub["number"]:
                    zeilen.append(f"- **{sub['number']} {sub['title']}**")
                else:
                    zeilen.append(f"- {sub['number']} {sub['title']}")
        zeilen.append("")

    return "\n".join(zeilen).strip()

def main():
    os.makedirs(DYNAMISCH_ORDNER, exist_ok=True)

    # 1. ALLES IM ORDNER LÖSCHEN (außer .gitkeep)
    for datei in os.listdir(DYNAMISCH_ORDNER):
        if datei == ".gitkeep":
            continue
        pfad = os.path.join(DYNAMISCH_ORDNER, datei)
        if os.path.isfile(pfad):
            os.remove(pfad)
            print(f"Gelöscht: {pfad}")

    # 2. Ueberschriften.json EINLESEN
    with open(JSON_DATEI, "r", encoding="utf-8") as f:
        kapitel_liste = json.load(f)

    if not kapitel_liste:
        print("Ueberschriften.json ist leer.")
        return

    anzahl_bloecke = (len(kapitel_liste) + 2) // 3

    # 3. GESAMTÜBERSICHT ERSTELLEN (Header einmal ganz oben + max. 3 Kapitel je Seite)
    gesamt_uebersicht = [baue_3er_folie(kapitel_liste, b_idx) for b_idx in range(anzahl_bloecke)]
    gesamt_pfad = os.path.join(DYNAMISCH_ORDNER, "00_Gesamtuebersicht_Inhalt.md")
    with open(gesamt_pfad, "w", encoding="utf-8") as out:
        out.write(MARP_HEADER + "\n\n---\n\n".join(gesamt_uebersicht) + "\n")
    print(f"Erstellt: {gesamt_pfad}")

    # 4. KAPITEL- & UNTERKAPITEL-FOLIEN ERSTELLEN (jeweils mit eigenem Header)
    for kap_idx, kap in enumerate(kapitel_liste):
        block_idx = kap_idx // 3
        kap_nr_clean = kap["number"].replace(".", "")

        # Kapitel-Startfolie
        kap_pfad = os.path.join(DYNAMISCH_ORDNER, f"{kap_nr_clean}.0_Kapitel_Inhalt.md")
        with open(kap_pfad, "w", encoding="utf-8") as out:
            out.write(MARP_HEADER + baue_3er_folie(kapitel_liste, block_idx, aktives_kap_nr=kap["number"]) + "\n")
        print(f"Erstellt: {kap_pfad}")

        # Unterkapitel-Folien
        for sub in kap["subtopics"]:
            sub_pfad = os.path.join(DYNAMISCH_ORDNER, f"{sub['number']}_Unterkapitel_Inhalt.md")
            with open(sub_pfad, "w", encoding="utf-8") as out:
                out.write(MARP_HEADER + baue_3er_folie(kapitel_liste, block_idx, aktives_sub_nr=sub["number"]) + "\n")
            print(f"Erstellt: {sub_pfad}")

if __name__ == "__main__":
    main()

