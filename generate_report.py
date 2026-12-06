from pathlib import Path
import re

ROOT = Path(__file__).parent
SOURCE = ROOT / "report.md"
OUTPUT = ROOT / "Role_of_Digital_Image_Processing_in_Data_Science.rtf"

def rtf_text(value):
    out = []
    for ch in value:
        if ch == '\\': out.append(r'\\')
        elif ch == '{': out.append(r'\{')
        elif ch == '}': out.append(r'\}')
        elif ch == '\n': out.append(r'\line ')
        elif ord(ch) > 127:
            n = ord(ch)
            if n > 32767: n -= 65536
            out.append(rf'\u{n}?')
        else: out.append(ch)
    return ''.join(out)

def run(text, bold=False, italic=False, size=24):
    flags = ('\\b ' if bold else '') + ('\\i ' if italic else '')
    return '{\\f0\\fs%d %s%s}' % (size, flags, rtf_text(text))

def paragraph(text='', align=None, before=0, after=100, first=True, size=24):
    alignment = {'center': r'\qc', 'left': r'\ql'}.get(align, '')
    indent = r'\fi360' if first else ''
    return rf'\pard\sb{before}\sa{after}\sl260\slmult1{indent}{alignment} {run(text, size=size)}\par '

def mixed_paragraph(text, align=None, before=0, after=100, first=True):
    alignment = {'center': r'\qc', 'left': r'\ql'}.get(align, '')
    indent = r'\fi360' if first else ''
    chunks = re.split(r'(\*\*.*?\*\*|\*.*?\*)', text)
    content = []
    for chunk in chunks:
        if not chunk: continue
        if chunk.startswith('**') and chunk.endswith('**'):
            content.append(run(chunk[2:-2], bold=True))
        elif chunk.startswith('*') and chunk.endswith('*'):
            content.append(run(chunk[1:-1], italic=True))
        else:
            content.append(run(chunk))
    return rf'\pard\sb{before}\sa{after}\sl260\slmult1{indent}{alignment} ' + ''.join(content) + r'\par '

def table(rows):
    widths = [2400, 2400, 2400]
    out = []
    for ri, row in enumerate(rows):
        out.append(r'\trowd\trgaph80\trleft0')
        x = 0
        for ci, _ in enumerate(row):
            x += widths[ci] if ci < len(widths) else 2400
            shading = r'\clcbpat9' if ri == 0 else ''
            out.append(rf'\cellx{x}{shading}')
        for ci, cell in enumerate(row):
            out.append(rf'\pard\intbl\sa40\sl220\slmult1 {run(cell, bold=(ri == 0), size=20)}\cell')
        out.append(r'\row')
    return ''.join(out) + r'\par '

def build():
    lines = SOURCE.read_text(encoding='utf-8').splitlines()
    out = [r'{\rtf1\ansi\deff0\viewkind4\uc1',
           r'{\fonttbl{\f0 Times New Roman;}{\f1 Courier New;}}',
           r'\paperw11907\paperh16840\margl1080\margr1080\margt940\margb900',
           r'\fs24\widowctrl',
           r'\header\pard\qc\fs18\i Assignment 2 | Role of Digital Image Processing in Data Science\par}',
           r'\footer\pard\qc\fs18 Page {\field{\*\fldinst PAGE}}\par}']
    in_code = False
    code = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('```'):
            if in_code:
                out.append(r'\pard\li360\sa100\sl180\slmult1\f1\fs16 ' + r'\line '.join(rtf_text(x) for x in code) + r'\f0\fs24\par ')
                code = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue
        if in_code:
            code.append(line)
            i += 1
            continue
        if not line.strip():
            i += 1
            continue
        if line.startswith('# '):
            out.append(paragraph(line[2:].strip(), align='center', after=120, first=False, size=32))
        elif line.startswith('## '):
            out.append(paragraph(line[3:].strip(), before=140, after=70, first=False, size=28))
        elif line.startswith('### '):
            out.append(paragraph(line[4:].strip(), before=90, after=50, first=False, size=24))
        elif line.startswith('**Figure '):
            out.append(paragraph(line.replace('**', ''), align='center', after=50, first=False, size=20))
        elif line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                current = lines[i]
                if not re.match(r'^\|\s*-', current):
                    rows.append([x.strip() for x in current.strip('|').split('|')])
                i += 1
            out.append(table(rows))
            continue
        elif line.startswith('\\[') or line.startswith('\\]') or line.startswith('\\'):
            out.append(paragraph(line.replace('\\[', '').replace('\\]', '').strip(), align='center', after=60, first=False, size=22))
        elif re.match(r'^\d+\. ', line):
            out.append(mixed_paragraph(line, first=False, after=35))
        elif line.startswith('**Keywords:**'):
            out.append(mixed_paragraph(line, first=False, after=100))
        else:
            out.append(mixed_paragraph(line, first=True))
        i += 1
    out.append('}')
    OUTPUT.write_text(''.join(out), encoding='ascii')
    words = re.findall(r"\b[\w’'-]+\b", SOURCE.read_text(encoding='utf-8'))
    print(f'Created: {OUTPUT}')
    print(f'Approximate report word count: {len(words)}')

if __name__ == '__main__':
    build()
