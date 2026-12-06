from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.sax.saxutils import escape
import re
from PIL import Image

ROOT = Path(__file__).parent
SRC = ROOT / 'report.md'
OUT = ROOT / 'Role_of_Digital_Image_Processing_in_Data_Science_FINAL.docx'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'

def w(tag, attrs='', body=''):
    return f'<w:{tag} xmlns:w="{W}"{attrs}>{body}</w:{tag}>'

def run(text, bold=False, italic=False, size=24, font='Times New Roman'):
    props = f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}"/><w:sz w:val="{size}"/>'
    if bold: props += '<w:b/>'
    if italic: props += '<w:i/>'
    return f'<w:r><w:rPr>{props}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>'

def inline(text, size=24):
    parts = re.split(r'(\*\*.*?\*\*|\*.*?\*)', text)
    out = []
    for p in parts:
        if not p: continue
        if p.startswith('**') and p.endswith('**'): out.append(run(p[2:-2], bold=True, size=size))
        elif p.startswith('*') and p.endswith('*'): out.append(run(p[1:-1], italic=True, size=size))
        else: out.append(run(p, size=size))
    return ''.join(out)

def math_text(text):
    # Convert the small LaTeX subset used in the report into readable Word text.
    text = text.strip().replace('\\qquad', '    ')
    text = text.replace('\\nabla', '∇').replace('\\partial', '∂').replace('\\sum', 'Σ')
    text = text.replace('\\Delta', 'Δ').replace('\\gamma', 'γ').replace('\\lambda', 'λ')
    text = text.replace('\\approx', '≈').replace('\\times', '×').replace('\\cdot', '·')
    text = text.replace('\\in', '∈').replace('\\sqrt', '√').replace('\\left', '').replace('\\right', '')
    for _ in range(3):
        text = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'(\1)/(\2)', text)
    text = text.replace('{', '').replace('}', '').replace('_', '')
    return text

def equation_para(text):
    ppr = '<w:spacing w:before="30" w:after="60" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/>'
    return f'<w:p><w:pPr>{ppr}</w:pPr>{run(math_text(text), italic=True, size=24, font="Cambria Math")}</w:p>'

def para(text='', kind='body'):
    if kind == 'title': before, after, align, size, first = 0, 160, 'center', 32, 0
    elif kind == 'h1': before, after, align, size, first = 180, 80, 'left', 28, 0
    elif kind == 'h2': before, after, align, size, first = 100, 50, 'left', 24, 0
    elif kind == 'caption': before, after, align, size, first = 0, 60, 'center', 20, 0
    elif kind == 'list': before, after, align, size, first = 0, 35, 'left', 24, 0
    else: before, after, align, size, first = 0, 100, 'left', 24, 360
    ppr = f'<w:spacing w:before="{before}" w:after="{after}" w:line="240" w:lineRule="auto"/>'
    if first: ppr += f'<w:ind w:firstLine="{first}"/>'
    if align == 'center': ppr += '<w:jc w:val="center"/>'
    return f'<w:p><w:pPr>{ppr}</w:pPr>{inline(text, size)}</w:p>'

def table(rows):
    out = ['<w:tbl><w:tblPr><w:tblBorders><w:top w:val="single" w:sz="4"/><w:left w:val="single" w:sz="4"/><w:bottom w:val="single" w:sz="4"/><w:right w:val="single" w:sz="4"/><w:insideH w:val="single" w:sz="4"/><w:insideV w:val="single" w:sz="4"/></w:tblBorders></w:tblPr>']
    for ri, rowv in enumerate(rows):
        out.append('<w:tr>')
        for cell in rowv:
            shade = '<w:shd w:fill="D9EAF7"/>' if ri == 0 else ''
            bold = ri == 0
            out.append(f'<w:tc><w:tcPr>{shade}</w:tcPr><w:p><w:pPr><w:spacing w:after="0"/></w:pPr>{run(cell, bold=bold, size=20)}</w:p></w:tc>')
        out.append('</w:tr>')
    out.append('</w:tbl><w:p/>')
    return ''.join(out)

def image_paragraph(rid, image_id, name):
    with Image.open(ROOT / 'figures' / name) as im:
        width, height = im.size
    cx = 6223000
    cy = int(cx * height / width)
    if cy > 2200000:
        cx = int(cx * 2200000 / cy)
        cy = 2200000
    drawing = f'''<w:drawing xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{image_id}" name="{name}"/><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic><pic:nvPicPr><pic:cNvPr id="{image_id}" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing>'''
    return f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="20" w:after="80"/></w:pPr>{drawing}</w:p>'

def build():
    lines = SRC.read_text(encoding='utf-8').splitlines()
    body = []
    images = []
    next_rid = 4
    image_id = 1
    in_code = False
    in_equation = False
    code = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('```'):
            if in_code:
                body.append(image_paragraph('rId3', image_id, 'figure1_workflow.png'))
                images.append((3, ROOT / 'figures' / 'figure1_workflow.png'))
                image_id += 1
                code = []; in_code = False
            else: in_code = True
            i += 1; continue
        if in_code:
            code.append(line); i += 1; continue
        if line.strip() == '\\[':
            in_equation = True; i += 1; continue
        if line.strip() == '\\]':
            in_equation = False; i += 1; continue
        if in_equation:
            body.append(equation_para(line)); i += 1; continue
        if not line.strip(): i += 1; continue
        if line.startswith('# '): body.append(para(line[2:], 'title'))
        elif line.startswith('## '): body.append(para(line[3:], 'h1'))
        elif line.startswith('### '): body.append(para(line[4:], 'h2'))
        elif line.startswith('**Figure '): body.append(para(line.replace('**',''), 'caption'))
        elif line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                if not re.match(r'^\|\s*-', lines[i]): rows.append([x.strip() for x in lines[i].strip('|').split('|')])
                i += 1
            body.append(table(rows)); continue
        elif line.startswith('\\[') or line.startswith('\\]') or line.startswith('\\'):
            body.append(para(line.replace('\\[','').replace('\\]','').strip(), 'caption'))
        elif line.startswith('[[FIGURE:'):
            filename = line.split(':', 1)[1].rstrip(']]').strip()
            rid = f'rId{next_rid}'
            body.append(image_paragraph(rid, image_id, filename))
            images.append((next_rid, ROOT / 'figures' / filename))
            next_rid += 1; image_id += 1
        elif re.match(r'^\d+\. ', line): body.append(para(line, 'list'))
        else: body.append(para(line, 'body'))
        i += 1
    sect = '<w:sectPr><w:pgSz w:w="11907" w:h="16840"/><w:pgMar w:top="940" w:right="1080" w:bottom="900" w:left="1080"/><w:footerReference w:type="default" r:id="rId1"/></w:sectPr>'
    document = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="{W}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:body>{"".join(body)}{sect}</w:body></w:document>'
    styles = f'<?xml version="1.0" encoding="UTF-8"?><w:styles xmlns:w="{W}"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="24"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:line="240" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults></w:styles>'
    footer = f'<?xml version="1.0" encoding="UTF-8"?><w:ftr xmlns:w="{W}"><w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:t>Page </w:t></w:r><w:fldSimple w:instr="PAGE"/></w:p></w:ftr>'
    content_types = '''<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>'''
    rels = '''<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'''
    rel_items = '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    for rid, path in images:
        rel_items += f'<Relationship Id="rId{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{path.name}"/>'
    doc_rels = f'''<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{rel_items}</Relationships>'''
    content_types = content_types.replace('</Types>', '<Default Extension="png" ContentType="image/png"/></Types>')
    with ZipFile(OUT, 'w', ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', content_types)
        z.writestr('_rels/.rels', rels)
        z.writestr('word/_rels/document.xml.rels', doc_rels)
        z.writestr('word/document.xml', document)
        z.writestr('word/styles.xml', styles)
        z.writestr('word/footer1.xml', footer)
        for _, path in images:
            z.write(path, f'word/media/{path.name}')
    print(f'Created: {OUT} ({OUT.stat().st_size} bytes)')

if __name__ == '__main__': build()
