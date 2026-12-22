
**Vorlesungseditor**  

ÖfFnen durch folgenden Link:

https://julian-blaskowitz.github.io/GWI_Knowledgebase/Strukturerstellung.html

Lädt die Vorlesungsstruktur.json Datei als Grundlage für die Struktureditierung.  
Kapitel und Unterkapiteln können erstellt oder gelöscht werden.  
Zuweisung der statischen und dynamischen Markdown-Dateien ist per drag&drop möglich.  
Automatische Erstellung dynamischer Markdowns (Inhaltsverzeichnisse).  
Automatische Zuweisung der dynamischen Markdowns für die Unterkapitel jeweils am Anfang, für die Einleitungskapitel am Ende.  
Speichern der Struktur unter Vorlesungsstruktur.json.  

Benötigt ein Token da im Hintergrund der Workflow dynamische-markdowns-generieren.yml ausgeführt wird.

**Token erstellen**

Voraussetzung: Schreibberechtigung im Repository vorhanden

1. Auf GitHub oben rechts über das Profilbild → Settings → Developer settings → Personal access tokens → Fine-grained tokens auf Generate new token klicken
2. Einen Namen für den Token sowie die Gültigkeitsdauer (Expiration) festlegen
3. Bei Repository access auf Only select repositories gehen und GWI_Knowledgebase auswählen
4. Unter Repository permissions bei Contents die Berechtigung auf Read and write stellen (optional auch Actions auf Read and write, falls Workflows direkt über den Editor gestartet werden sollen)
5. Unten auf Generate token klicken und den Token sofort kopieren, weil er danach nicht mehr angezeigt wird
6. Das Token im Vorlesungseditor oben einfügen und auf Token merken klicken

**Workflows:**  

**dynamische-markdowns-generieren.yml**  

Generiert aus der Datei Vorlesungsstruktur.json die dynamischen Markdown-Dateien. Dynamische Markdown-Dateien sind die Inhaltsverzeichnisse, die sich abhängig von den platzierten Inhalten in der Vorlesung ändern können.  
Ausführungart: manuell  
Zielordner: dynamische_Inhalte  

**erstelle_pdf_dateien.yml**  

Generiert aus der Datei Vorlesungsstruktur.json und den darin enthaltenen Angaben für die Markdown-Dateien die fertigen PDF-Dateien je Kapitel und insgesamt.  
Ausführungart: manuell  
Zielordner: Hauptordner  

**powerpoint_zu_png.yml**   

Erstellt aus einer hochgeladenen Powerpoint-Datei mit einer Abbildung / einen Model oder ähnlchem eine PNG-Datei damit diese in die jeweilige Markdown-Datei eingebunden werden kann.  
Ausführungart: automatisch  
Trigger: Upload einer Powerpoint-Datei im Inhalte-Ordner  
Zielordner: assets (spiegelt die Struktur aus dem Inhalte-Ordner für die jeweilige PNG-Datei)  
Besonderheit: Benötigt einen lokalen Windows-Runner; es müssen PowerPoint, Git, Python sowie die Python-Bibliotheken pywin32 und Pillow installiert sein.   

Ablauf:  
1. Powerpoint-Datei im hochladen  
2. Workflow wird gestartet und warten auf Ausführung des lokalen Runners  
3. Lokalen Runner auf dem eigenen PC den Workflow durchführen lassen (beispielsweise durch die run.cmd Datei in C:\actions-runner\actions-runner)  


**Lokalen Runner einrichten**  

1. In der oberen Menüleiste auf Settings klicken.
2. Zum Bereich Code and automation und scrollen und dort auf Actions klicken.
3. Auf Runner klicken.
4. Dort ist oben rechts der grüne Button New self-hosted runner.
5. Die Seite beinhaltet eine Anleitung zur Einrichtung des lokalen Runners.
   
**Design**  

Für die einheitliche Gestaltung aller Markdown-Dateien wird eine globale CSS-Vorlage verwendet.   
Diese Datei liegt im assets-Ordner und definiert neben dem allgemeinen Layout auch das Aussehen von Kopf- und Fußzeile.  


