import os
import sys
import shutil
import win32com.client
from PIL import Image, ImageChops, ImageOps

def trim_whitespace(image_path, padding=20):
    """Schneidet weißen Rand ab und fügt einen gleichmäßigen Abstand hinzu."""
    with Image.open(image_path) as img:
        rgb_img = img.convert("RGB")
        # Weißen Hintergrund als Referenz nehmen
        bg = Image.new("RGB", rgb_img.size, (255, 255, 255))
        diff = ImageChops.difference(rgb_img, bg)
        # Kleines Kompressionsrauschen herausfiltern
        diff = ImageChops.add(diff, diff, 2.0, -10)
        bbox = diff.getbbox()
        
        if bbox:
            # Auf den reinen Inhalt zuschneiden
            cropped = img.crop(bbox)
            # Gleichmäßigen weißen Rahmen (padding in Pixeln) ergänzen
            result = ImageOps.expand(cropped, border=padding, fill=(255, 255, 255))
            result.save(image_path)

def convert_pptx_to_png(pptx_files):
    powerpoint = win32com.client.Dispatch("PowerPoint.Application")
    
    try:
        for pptx_rel_path in pptx_files:
            pptx_abs_path = os.path.abspath(pptx_rel_path)
            if not os.path.exists(pptx_abs_path):
                print(f"Datei nicht gefunden: {pptx_abs_path}")
                continue

            clean_rel = pptx_rel_path.replace("\\", "/")
            if clean_rel.startswith("statische_inhalte/"):
                sub_path = clean_rel[len("statische_inhalte/"):]
            else:
                sub_path = clean_rel

            png_rel_path = os.path.join("assets", os.path.splitext(sub_path)[0] + ".png")
            png_abs_path = os.path.abspath(png_rel_path)
            os.makedirs(os.path.dirname(png_abs_path), exist_ok=True)

            presentation = powerpoint.Presentations.Open(pptx_abs_path, WithWindow=False)
            try:
                temp_dir = os.path.abspath("_temp_slides")
                if os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
                os.makedirs(temp_dir)

                presentation.SaveAs(temp_dir, 17)

                slides = sorted(os.listdir(temp_dir))
                if len(slides) == 1:
                    shutil.move(os.path.join(temp_dir, slides[0]), png_abs_path)
                    trim_whitespace(png_abs_path, padding=20)
                    print(f"Erstellt & zugeschnitten: {png_rel_path}")
                elif len(slides) > 1:
                    base_no_ext = os.path.splitext(png_abs_path)[0]
                    for idx, slide_file in enumerate(slides, start=1):
                        target = f"{base_no_ext}_{idx}.png"
                        shutil.move(os.path.join(temp_dir, slide_file), target)
                        trim_whitespace(target, padding=20)
                        print(f"Erstellt & zugeschnitten: {target}")
            finally:
                presentation.Close()
                if os.path.exists("_temp_slides"):
                    shutil.rmtree("_temp_slides")
    finally:
        powerpoint.Quit()

if __name__ == "__main__":
    files_to_process = sys.argv[1:]
    if files_to_process:
        convert_pptx_to_png(files_to_process)
