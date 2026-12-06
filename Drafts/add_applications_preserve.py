from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import xml.etree.ElementTree as ET


BASE = Path(__file__).parent
src = BASE / "Role_of_Digital_Image_Processing_in_Data_Science_FINAL.docx"
dst = BASE / "Role_of_Digital_Image_Processing_in_Data_Science_FINAL_with_Applications.docx"

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML = "http://www.w3.org/XML/1998/namespace"
ET.register_namespace("w", W)
ET.register_namespace("r", "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
ET.register_namespace("m", "http://schemas.openxmlformats.org/officeDocument/2006/math")
ET.register_namespace("wp", "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing")
ET.register_namespace("a", "http://schemas.openxmlformats.org/drawingml/2006/main")
ET.register_namespace("pic", "http://schemas.openxmlformats.org/drawingml/2006/picture")


def qn(local):
    return f"{{{W}}}{local}"


def text_of(elem):
    return "".join(t.text or "" for t in elem.iter(qn("t"))).strip()


def run(text, bold=False):
    r = ET.Element(qn("r"))
    rpr = ET.SubElement(r, qn("rPr"))
    fonts = ET.SubElement(rpr, qn("rFonts"))
    fonts.set(qn("ascii"), "Times New Roman")
    fonts.set(qn("hAnsi"), "Times New Roman")
    fonts.set(qn("cs"), "Times New Roman")
    ET.SubElement(rpr, qn("sz")).set(qn("val"), "24")
    ET.SubElement(rpr, qn("szCs")).set(qn("val"), "24")
    if bold:
        ET.SubElement(rpr, qn("b"))
        ET.SubElement(rpr, qn("bCs"))
    t = ET.SubElement(r, qn("t"))
    t.set(f"{{{XML}}}space", "preserve")
    t.text = text
    return r


def para(text, bold=False, before=0, after=80):
    p = ET.Element(qn("p"))
    ppr = ET.SubElement(p, qn("pPr"))
    spacing = ET.SubElement(ppr, qn("spacing"))
    spacing.set(qn("before"), str(before))
    spacing.set(qn("after"), str(after))
    spacing.set(qn("line"), "240")
    spacing.set(qn("lineRule"), "auto")
    p.append(run(text, bold=bold))
    return p


section = [
    ("10. Additional Applications and Future Scope", True, 120, 100),
    (
        "The same image-processing principles become especially valuable when images are treated as repeated measurements of places and events. In such settings, the output is not only a visually improved picture; it is a structured dataset that can be joined with socioeconomic, weather, or geographic information.",
        False,
        0,
        80,
    ),
    (
        "10.1 Nighttime Lights and Economic Monitoring", True, 80, 60
    ),
    (
        "Satellite nighttime-light images provide a useful proxy for human activity. A data-science workflow first calibrates brightness values between dates and sensors, removes transient effects such as clouds or fires, and creates a consistent raster over the region of interest. Thresholding and connected-component analysis can separate persistent settlements from isolated bright pixels. The resulting features—mean radiance, illuminated area, growth rate, and seasonal stability—can then be combined with population, electricity, or household-survey data. Regression and machine-learning models have used these features to estimate local economic activity and identify places where development is changing faster than official statistics. The important limitation is that light is an indirect measurement: industrial facilities, roads, and wealthy neighbourhoods can be over-represented, while informal or rural activity can be under-represented. Therefore, calibration, uncertainty reporting, and ground data remain essential.",
        False,
        0,
        80,
    ),
    (
        "10.2 Road-Network Extraction and Urban Planning", True, 80, 60
    ),
    (
        "Aerial and satellite images can also be converted into road graphs. After radiometric correction and resizing, a segmentation model labels road pixels. Morphological opening and closing remove small gaps and noise, while skeletonization reduces a wide road region to a one-pixel centreline. Junctions become graph nodes and connected centreline segments become edges. This representation supports route planning, travel-time estimation, accessibility analysis, and detection of missing links after a disaster. It is more useful to a data scientist than a simple highlighted image because graph algorithms can measure connectivity, bottlenecks, and the effect of adding a proposed road. Evaluation should include both pixel overlap and network-level correctness: a prediction may have high area-based accuracy while still breaking an important junction. Shadows, trees, parked vehicles, construction, and visually similar waterways are common sources of error, so post-processing and local validation are necessary.",
        False,
        0,
        80,
    ),
    (
        "10.3 Forestry and Environmental Monitoring", True, 80, 60
    ),
    (
        "In environmental monitoring, image processing makes change measurable across large areas. A multispectral image can be transformed into indices such as NDVI, followed by cloud masking, segmentation, and connected-component analysis. Comparing aligned images from different dates reveals forest loss, wildfire scars, crop expansion, and fragmentation. A useful pipeline stores not only the changed pixels but also patch area, perimeter, compactness, distance to roads, and the connectivity of remaining habitat. These features can be used to prioritise field inspections and to model biodiversity risk. The method is powerful but sensitive to registration errors, seasonal vegetation cycles, atmospheric conditions, and sensor differences. A robust system therefore uses temporal baselines, confidence masks, and human review for high-impact decisions.",
        False,
        0,
        80,
    ),
    (
        "Future systems will increasingly combine imagery with weather, mobility, census, and geospatial data. Self-supervised learning can reduce the need for labelled images, while edge and federated processing can lower bandwidth and protect sensitive data. These advances make it even more important to preserve interpretability, document preprocessing choices, and report uncertainty alongside model predictions.",
        False,
        0,
        80,
    ),
]


with ZipFile(src, "r") as zin:
    document_xml = zin.read("word/document.xml")
    root = ET.fromstring(document_xml)
    body = root.find(qn("body"))
    if body is None:
        raise RuntimeError("Could not locate the document body")

    refs = None
    for child in list(body):
        if child.tag == qn("p") and text_of(child).lower().startswith("references"):
            refs = child
            break
    if refs is None:
        raise RuntimeError("Could not locate the References heading")

    insert_at = list(body).index(refs)
    for offset, (txt, is_bold, before, after) in enumerate(section):
        body.insert(insert_at + offset, para(txt, bold=is_bold, before=before, after=after))

    # Add only compact, relevant references at the end of the existing list.
    last_p = None
    for child in list(body):
        if child.tag == qn("p") and text_of(child).startswith("18."):
            last_p = child
    if last_p is not None:
        ref_items = [
            "19. Bastani, F., et al. (2018). RoadTracer: Automatic Extraction of Road Networks from Aerial Images. CVPR, 4720–4728.",
            "20. Hansen, M. C., et al. (2013). High-Resolution Global Maps of 21st-Century Forest Cover Change. Science, 342(6160), 850–853.",
            "21. Jean, N., et al. (2016). Combining satellite imagery and machine learning to predict poverty. Science, 353(6301), 790–794.",
        ]
        last_index = list(body).index(last_p)
        for offset, txt in enumerate(ref_items, 1):
            body.insert(last_index + offset, para(txt, after=40))

    new_xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)

    with ZipFile(dst, "w", ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = new_xml if item.filename == "word/document.xml" else zin.read(item.filename)
            zout.writestr(item, data)

print(dst)
