import glob
from pptx import Presentation

ZIEL_SCHRIFTART = "Arial"  # Hier gewünschte Schriftart eintragen

for pfad in glob.glob("**/*.pptx", recursive=True):
    prs = Presentation(pfad)

    # 1. Folienmaster und Layouts anpassen
    for master in prs.slide_masters:
        for shape in master.shapes:
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    for run in p.runs:
                        run.font.name = ZIEL_SCHRIFTART

    # 2. Einzelne Folien und Tabellen anpassen
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    for run in p.runs:
                        run.font.name = ZIEL_SCHRIFTART
            if shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        for p in cell.text_frame.paragraphs:
                            for run in p.runs:
                                run.font.name = ZIEL_SCHRIFTART

    prs.save(pfad)
