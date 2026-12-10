"""Copy the lab sheets shown on the lab pages into portal/public/sheets/, without the
document properties (author, last editor, company) and comments that Word stores inside.

  course/.venv/Scripts/python portal/scripts/copy-sheets.py
"""
import pathlib, re, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAST = ROOT / 'Past Material'
OUT = ROOT / 'portal/public/sheets'
SHEETS = {  # key in src/lib/labs.js -> sheet
    'lab8': 'Sections 1/Lab 8 Wk10.docx',
    's2-lab9': 'Section 2/Lab9 - Python I _Automated Checking_ (1).docx',
    's2-lab9a': 'Section 2/Lab9A - Python II (1).docx',
}
DROP = re.compile(r'^(customXml/|word/comments|word/people|docProps/custom)')

def clean_props(xml: str) -> str:
    for tag in ('dc:creator', 'cp:lastModifiedBy', 'dc:title', 'dc:subject', 'cp:keywords', 'dc:description', 'Company', 'Manager'):
        xml = re.sub(rf'<{tag}>[^<]*</{tag}>', f'<{tag}></{tag}>', xml)
    return xml

OUT.mkdir(parents=True, exist_ok=True)
for key, rel in SHEETS.items():
    src, dst = PAST / rel, OUT / f'{key}.docx'
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if DROP.match(item.filename):
                continue
            data = zin.read(item.filename)
            if item.filename in ('docProps/core.xml', 'docProps/app.xml'):
                data = clean_props(data.decode('utf-8')).encode('utf-8')
            elif item.filename == '[Content_Types].xml' or item.filename.endswith('.rels'):
                text = data.decode('utf-8')
                text = re.sub(r'<(Override|Relationship)\b[^>]*(customXml|comments|people|custom\.xml)[^>]*/>', '', text)
                data = text.encode('utf-8')
            zout.writestr(item, data)
    print(f'{key}: {dst.stat().st_size // 1024} KB')
