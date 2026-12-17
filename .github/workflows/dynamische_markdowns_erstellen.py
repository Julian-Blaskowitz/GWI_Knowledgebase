import json
import os

JSON_DATEI = os.environ.get("JSON_DATEI", "Vorlesungsstruktur.json")
DYNAMISCH_ORDNER = "dynamische_inhalte"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

MARP_HEADER = """---
marp: true
theme: global_css
header: '&nbsp;'
footer: '&nbsp;'
paginate: true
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
        sichtbare_subtopics = [
            sub for sub in kap["subtopics"]
            if not sub["Unterkapitel"].endswith(".0")
        ]

        # Komplettes Hauptkapitel aktiv (großer Balken + Pfeil)
        if aktives_kap_nr == kap["Kapitel"] and not aktives_sub_nr:
            zeilen.append(f"> **{kap['Kapitel']} {kap['title']}**")
            for sub in sichtbare_subtopics:
                zeilen.append(f"> - {sub['Unterkapitel']} {sub['title']}")

        # Einzelnes Unterkapitel aktiv (schmaler Balken + Pfeil) oder Kapitel inaktiv
        else:
            zeilen.append(f"**{kap['Kapitel']} {kap['title']}**")
            for sub in sichtbare_subtopics:
                if aktives_sub_nr == sub["Unterkapitel"]:
                    zeilen.append(f"- **{sub['Unterkapitel']} {sub['title']}**")
                else:
                    zeilen.append(f"- {sub['Unterkapitel']} {sub['title']}")
        zeilen.append("")

    return "\n".join(zeilen).strip()

def schreibe_falls_neu_oder_geaendert(pfad: str, neuer_inhalt: str) -> bool:
    """Schreibt die Datei nur, wenn sie noch nicht existiert oder sich der Inhalt geändert hat."""
    if os.path.exists(pfad):
        with open(pfad, "r", encoding="utf-8") as f:
            alter_inhalt = f.read()
        if alter_inhalt == neuer_inhalt:
            return False

    with open(pfad, "w", encoding="utf-8") as out:
        out.write(neuer_inhalt)
    return True

def main():
    os.makedirs(DYNAMISCH_ORDNER, exist_ok=True)

    # 1. Vorlesungsstruktur.json EINLESEN
    with open(JSON_DATEI, "r", encoding="utf-8") as f:
        kapitel_liste = json.load(f)

    if not kapitel_liste:
        print(f"{JSON_DATEI} ist leer.")
        return

    anzahl_bloecke = (len(kapitel_liste) + 2) // 3
    gesamt_hat_aenderung = False
    gueltige_basisnamen = {"00_Gesamtuebersicht_Inhalt"}

    # 2. UNTERKAPITEL & EINZELKAPITEL PRÜFEN (auf Basis bestehender Dateien)
    for kap_idx, kap in enumerate(kapitel_liste):
        block_idx = kap_idx // 3
        kap_nr_clean = kap["Kapitel"].replace(".", "")
        kapitel_hat_aenderung = False

        kap_basisname = f"{kap_nr_clean}.0_Kapitel_Inhalt"
        gueltige_basisnamen.add(kap_basisname)

        # Unterkapitel-Folien prüfen & nur bei Neuheit/Änderung schreiben
        for sub in kap["subtopics"]:
            # Für .0-Unterkapitel keine eigene Unterkapitel-Folie erstellen
            if sub["Unterkapitel"].endswith(".0"):
                continue

            sub_basisname = f"{sub['Unterkapitel']}_Unterkapitel_Inhalt"
            gueltige_basisnamen.add(sub_basisname)

            sub_pfad = os.path.join(DYNAMISCH_ORDNER, f"{sub_basisname}.md")
            sub_inhalt = MARP_HEADER + baue_3er_folie(kapitel_liste, block_idx, aktives_sub_nr=sub["Unterkapitel"]) + "\n"

            if schreibe_falls_neu_oder_geaendert(sub_pfad, sub_inhalt):
                print(f"Neu/Aktualisiert: {sub_pfad}")
                kapitel_hat_aenderung = True
            else:
                print(f"Unverändert:      {sub_pfad}")

        # Einzelkapitel-Startfolie nur schreiben, wenn im Kapitel etwas neu ist oder die Datei fehlt
        kap_pfad = os.path.join(DYNAMISCH_ORDNER, f"{kap_basisname}.md")
        kap_inhalt = MARP_HEADER + baue_3er_folie(kapitel_liste, block_idx, aktives_kap_nr=kap["Kapitel"]) + "\n"

        if kapitel_hat_aenderung or not os.path.exists(kap_pfad):
            if schreibe_falls_neu_oder_geaendert(kap_pfad, kap_inhalt):
                print(f"Neu/Aktualisiert: {kap_pfad}")
                gesamt_hat_aenderung = True
        else:
            print(f"Unverändert:      {kap_pfad}")

    # 3. GESAMTÜBERSICHT NUR AKTUALISIEREN, WENN EIN KAPITEL/UNTERKAPITEL NEU IST
    gesamt_pfad = os.path.join(DYNAMISCH_ORDNER, "00_Gesamtuebersicht_Inhalt.md")
    gesamt_uebersicht = [baue_3er_folie(kapitel_liste, b_idx) for b_idx in range(anzahl_bloecke)]
    gesamt_inhalt = MARP_HEADER + "\n\n---\n\n".join(gesamt_uebersicht) + "\n"

    if gesamt_hat_aenderung or not os.path.exists(gesamt_pfad):
        if schreibe_falls_neu_oder_geaendert(gesamt_pfad, gesamt_inhalt):
            print(f"Neu/Aktualisiert: {gesamt_pfad}")
    else:
        print(f"Unverändert:      {gesamt_pfad}")

    # 4. NICHT MEHR GENUTZTE DATEIEN (.md & .pdf) LÖSCHEN
    for datei in os.listdir(DYNAMISCH_ORDNER):
        if datei == ".gitkeep":
            continue
        pfad = os.path.join(DYNAMISCH_ORDNER, datei)
        if not os.path.isfile(pfad):
            continue

        basisname, _ = os.path.splitext(datei)
        if basisname not in gueltige_basisnamen:
            os.remove(pfad)
            print(f"Veraltet & gelöscht: {pfad}")

if __name__ == "__main__":
    main()
