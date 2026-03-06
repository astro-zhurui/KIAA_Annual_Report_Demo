from pathlib import Path
from pypdf import PdfWriter

path_cover = "/Users/rui/Writing/Demo_for_Annual_Report/cover/cover.pdf"
path_thesis = "/Users/rui/Writing/Demo_for_Annual_Report/demo.pdf"
path_final = "/Users/rui/Downloads/zhurui_demo.pdf"

merger = PdfWriter()
for pdf in [path_cover, path_thesis]:
    pdf = Path(pdf)
    if not pdf.exists():
        raise FileNotFoundError(pdf)
    else:
        merger.append(pdf)

merger.write(path_final)
merger.close()

print(f"{'='*10} saved at {path_final} {'='*10}")