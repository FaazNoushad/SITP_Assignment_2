from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import xml.etree.ElementTree as ET

BASE = Path(__file__).parent
src = BASE / "Role_of_Digital_Image_Processing_in_Data_Science_FINAL_with_Applications.docx"
dst = BASE / "Role_of_Digital_Image_Processing_in_Data_Science_FINAL_with_Applications_shortened.docx"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
ET.register_namespace("w", W)
ET.register_namespace("r", "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
ET.register_namespace("m", "http://schemas.openxmlformats.org/officeDocument/2006/math")
ET.register_namespace("wp", "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing")
ET.register_namespace("a", "http://schemas.openxmlformats.org/drawingml/2006/main")
ET.register_namespace("pic", "http://schemas.openxmlformats.org/drawingml/2006/picture")

def qn(local):
    return f"{{{W}}}{local}"

def ptext(p):
    return "".join(t.text or "" for t in p.iter(qn("t")))

replacements = {
    "The same image-processing principles become especially valuable":
        "Image processing is especially valuable when repeated images become measurements of places and events. The results can be joined with socioeconomic, weather, and geographic data.",
    "Satellite nighttime-light images provide a useful proxy":
        "Satellite nighttime-light images provide a proxy for human activity. A workflow calibrates brightness across dates and sensors, removes clouds or fires, and creates a consistent raster. Thresholding and connected components separate persistent settlements from isolated bright pixels. Features such as mean radiance, illuminated area, growth, and seasonal stability can be combined with population or survey data to estimate local economic activity. However, lighting is indirect: industrial and wealthy areas may be over-represented, while rural activity may be missed. Calibration, uncertainty reporting, and ground data are therefore essential.",
    "Aerial and satellite images can also be converted into road graphs":
        "Aerial and satellite images can be converted into road graphs. A segmentation model labels road pixels; morphology removes gaps and noise, and skeletonization produces a centreline. Junctions become nodes and road segments become edges, supporting route planning, accessibility analysis, and disaster-response mapping. Graph evaluation is important because good pixel overlap can still hide a broken junction. Shadows, trees, vehicles, construction, and waterways require post-processing and local validation.",
    "In environmental monitoring, image processing makes change measurable":
        "In environmental monitoring, image processing makes change measurable across large areas. Multispectral images can produce NDVI after cloud masking and segmentation. Comparing aligned dates reveals forest loss, wildfire scars, crop expansion, and fragmentation. Patch area, perimeter, compactness, and habitat connectivity help prioritise field inspections. Results remain sensitive to registration, seasons, atmosphere, and sensor differences, so temporal baselines, confidence masks, and human review are needed.",
    "Future systems will increasingly combine imagery with weather":
        "Future systems will combine imagery with weather, mobility, census, and geospatial data. Self-supervised, edge, and federated methods may reduce labelling, bandwidth, and privacy risks. Interpretability, documented preprocessing, and uncertainty should remain part of every deployment.",
}

with ZipFile(src, "r") as zin:
    root = ET.fromstring(zin.read("word/document.xml"))
    changed = 0
    for p in root.iter(qn("p")):
        old = ptext(p)
        for prefix, new_text in replacements.items():
            if old.startswith(prefix):
                texts = list(p.iter(qn("t")))
                if len(texts) != 1:
                    raise RuntimeError(f"Unexpected run structure for paragraph: {old[:60]}")
                texts[0].text = new_text
                changed += 1
                break
    if changed != len(replacements):
        raise RuntimeError(f"Expected {len(replacements)} application paragraphs, changed {changed}")
    new_xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    with ZipFile(dst, "w", ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            zout.writestr(item, new_xml if item.filename == "word/document.xml" else zin.read(item.filename))

print(dst)
