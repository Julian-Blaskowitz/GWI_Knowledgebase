
**Editor**  

Öfnen durch folgenden Link:

https://julian-blaskowitz.github.io/GWI_Knowledgebase/Strukturerstellung.html

Lädt die Vorlesungsstruktur.json Datei als Grundlage für die Struktur.  
Kapitel und Unterkapiteln können erstellt oder gelöscht werden.  
Zuweisung der statischen und dynamischen Markdown-Dateien ist per drag&drop möglich.  
Automatische Erstellung dynamischer Markdowns (Inhaltsverzeichnisse).  
Automatische Zuweisung der dynamischen Markdowns für die Unterkapitel jeweils am Anfang, für die Einleitungskapitel am Ende.  
Speichern der Struktur unter Vorlesungsstruktur.json.  

Benötigt ein Token da im Hintergrund der Workflow dynamische-markdowns-generieren.yml ausgeführt wird.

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
1. Powerpoint hochladen
2. Workflow wird gestartet und warten auf Ausführung des lokalen Runners
3. Lokalen Runner auf dem eigenen PC den Workflow durchführen lassen (beispielsweise durch die run.cmd Datei in C:\actions-runner\actions-runner)


**Lokalen Runner einrichten**  

1. In der oberen Menüleiste auf Settings klicken.
2. Zum Bereich Code and automation und scrollen und dort auf Actions klicken.
3. Auf Runner klicken.
4. Dort findest du oben rechts den grünen Button New self-hosted runner.
5. Die Seite beinhaltet eine Anleitung zur Einrichtung des lokalen Runners.


