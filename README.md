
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

Erzeugt auf Basis der Datei Vorlesungsstruktur.json sowie den darin verknüpften Markdown-Dateien die fertigen PDF-Dokumente sowohl für jedes einzelne Kapitel als auch als Gesamtdokument.  
• Ausführungsart: Manuell  
• Zielordner: Hauptordner des Projekts  

**powerpoint_zu_png.yml**   

Erstellt automatisch PNG-Grafiken aus PowerPoint-Dateien, in denen einzelne Modelle oder Abbildungen freigestellt bzw. isoliert vorbereitet wurden,  
sodass diese direkt in das jeweilige Markdown-Dokument integriert werden können.
• Ausführungsart: Automatischer Start, manuelle Verarbeitung über den lokalen Runner  
• Zielordner: assets (übernimmt die exakte Ordnerstruktur aus Inhalte als Ablageort für die erzeugten PNG-Dateien)  
• Besonderheit: Erfordert einen lokalen Windows-Runner mit installiertem Microsoft PowerPoint, Git und Python sowie den Python-Bibliotheken pywin32 und Pillow

Ablauf:  
1. Datei hochladen: Laden Sie die PowerPoint-Datei in den Ordner Inhalte unter dem entsprechenden Thema hoch  
2. Workflow-Start abwarten: Der automatisierte Workflow startet daraufhin und wartet auf die Verarbeitung durch einen lokalen Runner  
3. Lokalen Runner ausführen: Starten Sie den Runner auf Ihrem eigenen PC (z. B. über die Datei run.cmd unter C:\actions-runner\actions-runner), damit der Workflow ausgeführt wird  


**Lokalen Runner einrichten**  

1. In der oberen Menüleiste auf Settings klicken  
2. Zum Bereich Code and automation und scrollen und dort auf Actions klicken  
3. Auf Runner klicken  
4. Dort ist oben rechts der grüne Button New self-hosted runner  
5. Die Seite beinhaltet eine Anleitung zur Einrichtung des lokalen Runners  
   
**Design**  

Für die einheitliche Gestaltung aller Markdown-Dateien wird eine globale CSS-Vorlage verwendet.   
Diese Datei liegt im assets-Ordner und definiert neben dem allgemeinen Layout auch das Aussehen von Kopf- und Fußzeile.  


