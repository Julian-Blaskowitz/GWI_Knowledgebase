# Ordnerstruktur

## .github/workflows/
Beinhaltet die Workflows und Hilfsdateien falls notwendig.

## statische_inhalte
Beinhaltet je Thema die statischen Markdown-Dateien sowie falls Abbildungen vorliegen die entsprechenden PowerPoint-Dateien.

## dynamische_inhalte
Beinhaltet die Markdown-Dateien für die dynamischen Inhaltsverzeichnisse inklusive der zugehörigen PDF-Vorschau.

## assets
Beinhaltet die globale CSS-Datei sowie Bilder, die in die Markdown-Dateien eingebunden werden. Durch einen Workflow wird dabei die Ordnerstruktur des inhalte-Ordners exakt gespiegelt.  
Beispiel:  
**inhalte**/Daten_Informationen_und_Wissen (beinhaltet Markdown- und Powerpoint-Dateien)  
**assets**/Daten_Informationen_und_Wissen (beinhaltet PNG-Dateien die aus den Powerpoint-Dateien gebildet werden)  

## pdf_dateien
Beinhaltet die fertigen PDF-Dateien, die mit MARP erstellt wurden.  

# Vorlesungseditor  

Der Editor dient zur visuellen Pflege der Vorlesungsstruktur und ist unter folgendem Link erreichbar:  
https://julian-blaskowitz.github.io/GWI_Knowledgebase/strukturerstellung.html


| Funktion | Beschreibung |
| :--- | :--- |
| **Strukturverwaltung** | Lädt die `Vorlesungsstruktur.json` als Grundlage. Kapitel und Unterkapitel lassen sich flexibel erstellen, löschen und per Drag & Drop sortieren. |
| **Inhaltszuweisung** | Statische und dynamische Markdown-Dateien können einfach per Drag & Drop den jeweiligen Kapiteln zugeordnet werden. |
| **Dynamische Inhaltsverzeichnisse** | Ermöglicht die automatische Generierung der dynamischen Markdown-Dateien sowie deren automatische Platzierung (bei Unterkapiteln jeweils am Anfang, bei Einleitungskapiteln am Ende). |
| **Speichern** | Schreibt die aktualisierte Struktur direkt zurück in die Datei `Vorlesungsstruktur.json` auf GitHub. |


Voraussetzung: Für die Nutzung ist ein GitHub-Token erforderlich, da beim Speichern und Aktualisieren im Hintergrund der Workflow dynamische-markdowns-generieren.yml ausgeführt wird  

## Token erstellen

**Voraussetzung: Schreibberechtigung im Repository vorhanden**  

1. Auf GitHub oben rechts über das Profilbild → Settings → Developer settings → Personal access tokens → Fine-grained tokens auf Generate new token klicken
2. Einen Namen für den Token sowie die Gültigkeitsdauer (Expiration) festlegen
3. Bei Repository access auf Only select repositories gehen und GWI_Knowledgebase auswählen
4. Unter Repository permissions bei Contents die Berechtigung auf Read and write stellen (optional auch Actions auf Read and write, falls Workflows direkt über den Editor gestartet werden sollen)
5. Unten auf Generate token klicken und den Token sofort kopieren, weil er danach nicht mehr angezeigt wird
6. Das Token im Vorlesungseditor oben einfügen und auf Token merken klicken

# Workflows  

## dynamische-markdowns-generieren.yml  

Erzeugt auf Basis der Datei Vorlesungsstruktur.json die dynamischen Markdown-Dateien also die Inhaltsverzeichnisse, die sich je nach den platzierten Inhalten innerhalb der Vorlesung automatisch anpassen. Zusätzlich werden die entsprechenden PDF-Dateien als Vorschau generiert.  

**Ausführungsart:** Manuell oder automatisch durch den Editor    
**Zielordner:** dynamische_Inhalte   

## erstelle_pdf_dateien_vorlesung.yml

Erzeugt auf Basis der Datei Vorlesungsstruktur.json sowie den darin verknüpften Markdown-Dateien die fertigen PDF-Dokumente für die Vorlesung sowohl für jedes einzelne Kapitel als auch als Gesamtdokument.

**Ausführungsart:** Manuell    
**Zielordner:** pdf_dateien/aktuelles_datum (und Nummerierung bei mehreren Erstellungen an einem Tag)

## powerpoint_zu_png.yml  

Erstellt automatisch PNG-Grafiken aus PowerPoint-Dateien, in denen einzelne Modelle oder Abbildungen freigestellt bzw. isoliert vorbereitet wurden,
sodass diese direkt in das jeweilige Markdown-Dokument integriert werden können.  
Bei der Erstellung der PNG-Datei wird umrandender Whitespace automatisch auf einen gleichmäßigen Abstand von 20 Pixeln reduziert.  

**Bedingungen für eine PNG-Datei-Erstellung:** Im gespiegelten Zielordner unter assets/ ist entweder noch keine passende PNG-Datei vorhanden oder die PowerPoint-Datei wurde nach der letzten Erstellung der zugehörigen PNG-Datei geändert.  
**Ausführungsart:** Manueller Start und Verarbeitung über den lokalen Runner  
**Zielordner:** assets (übernimmt die exakte Ordnerstruktur aus statische_inhalte als Ablageort für die erzeugten PNG-Dateien)   
**Besonderheit:** Erfordert einen lokalen Windows-Runner mit installiertem Microsoft PowerPoint, Git und Python sowie den Python-Bibliotheken pywin32 und Pillow  

**Ablauf:**  
1. Datei(en) hochladen oder ersetzen: Die PowerPoint-Datei in den Ordner statische_inhalte unter dem entsprechenden Thema neu hochladen oder die bestehende Datei ersetzen, da eine direkte Bearbeitung in GitHub nicht möglich ist.  
2. Workflow starten: Unter Actions den Workflow starten, sobald das Hochladen oder Ersetzen der PowerPoint-Dateien abgeschlossen ist.  
3. Lokalen Runner ausführen: Den Runner auf dem eigenen PC starten (z. B. über die Datei run.cmd unter C:\actions-runner\actions-runner), damit der Workflow ausgeführt wird.   


# Lokalen Runner einrichten  

1. In der oberen Menüleiste auf Settings klicken  
2. Zum Bereich Code and automation und scrollen und dort auf Actions klicken  
3. Auf Runner klicken  
4. Dort ist oben rechts der grüne Button New self-hosted runner  
5. Die Seite beinhaltet eine Anleitung zur Einrichtung des lokalen Runners  
   
# Design  

Für die einheitliche Gestaltung aller Markdown-Dateien wird eine globale CSS-Vorlage verwendet.   
Diese Datei liegt im assets-Ordner und definiert neben dem allgemeinen Layout auch das Aussehen von Kopf- und Fußzeile.  


