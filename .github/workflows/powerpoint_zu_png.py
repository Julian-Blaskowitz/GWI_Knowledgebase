import os
import sys
import shutil
import win32com.client

def convert_pptx_to_png(pptx_files):
    # PowerPoint im Hintergrund starten
    powerpoint = win32com.client.Dispatch("PowerPoint.Application")
    
    try:
        for pptx_rel_path in pptx_files:
            pptx_abs_path = os.path.abspath(pptx_rel_path)
            if not os.path.exists(pptx_abs_path):
                print(f"Datei nicht gefunden: {pptx_abs_path}")
                continue

            # Gespiegelten Zielpfad in assets/ berechnen
            # Aus "statische_inhalte/Ordner/Datei.pptx" wird "assets/Ordner/Datei.png"
            clean_rel = pptx_rel_path.replace("\\", "/")
            if clean_rel.startswith("statische_inhalte/"):
                sub_path = clean_rel[len("statische_inhalte/"):]
            else:
                sub_path = clean_rel

            png_rel_path = os.path.join("assets", os.path.splitext(sub_path)[0] + ".png")
            png_abs_path = os.path.abspath(png_rel_path)
            os.makedirs(os.path.dirname(png_abs_path), exist_ok=True)

            # PowerPoint öffnet Datei ohne sichtbares Fenster
            presentation = powerpoint.Presentations.Open(pptx_abs_path, WithWindow=False)
            try:
                # Temporärer Export-Ordner (PowerPoint exportiert pro Folie eine PNG: Folie1.PNG, Folie2.PNG, ...)
                temp_dir = os.path.abspath("_temp_slides")
                if os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
                os.makedirs(temp_dir)

                # Alle Folien als PNG exportieren (17 = ppSaveAsPNG)
                presentation.SaveAs(temp_dir, 17)

                slides = sorted(os.listdir(temp_dir))
                if len(slides) == 1:
                    # Bei 1 Folie direkt als <Dateiname>.png speichern
                    shutil.move(os.path.join(temp_dir, slides[0]), png_abs_path)
                    print(f"Erstellt: {png_rel_path}")
                elif len(slides) > 1:
                    # Bei mehreren Folien als <Dateiname>_1.png, <Dateiname>_2.png usw. speichern
                    base_no_ext = os.path.splitext(png_abs_path)[0]
                    for idx, slide_file in enumerate(slides, start=1):
                        target = f"{base_no_ext}_{idx}.png"
                        shutil.move(os.path.join(temp_dir, slide_file), target)
                        print(f"Erstellt: {target}")
            finally:
                presentation.Close()
                if os.path.exists("_temp_slides"):
                    shutil.rmtree("_temp_slides")
    finally:
        powerpoint.Quit()

if __name__ == "__main__":
    # Alle übergebenen Dateipfade aus dem Workflow verarbeiten
    files_to_process = sys.argv[1:]
    if files_to_process:
        convert_pptx_to_png(files_to_process)
