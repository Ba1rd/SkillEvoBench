"""Deterministic OOXML for the budget fixtures. Only rectangular integer/text sheets."""
from io import BytesIO
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape, quoteattr
from zipfile import ZipFile, ZipInfo, ZIP_STORED

S = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P = "http://schemas.openxmlformats.org/package/2006/relationships"
C = "http://schemas.openxmlformats.org/package/2006/content-types"


def column(n):
    name = ""
    while n:
        n, rem = divmod(n - 1, 26)
        name = chr(65 + rem) + name
    return name


def write_book(tabs):
    # Stored entries guarantee identical fixture bytes across zlib versions.
    out = BytesIO()
    with ZipFile(out, "w") as book:
        def put(name, xml):
            info = ZipInfo(name, date_time=(2000, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.compress_type = ZIP_STORED
            book.writestr(info, ('<?xml version="1.0" encoding="UTF-8"?>' + xml).encode())

        rels, sheets, types = [], [], [
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
            '<Default Extension="xml" ContentType="application/xml"/>'
        ]

        def override(name, sub):
            types.append(f'<Override PartName="/xl/{name}" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.{sub}+xml"/>')

        override("workbook.xml", "sheet.main")
        for n, (label, data) in enumerate(tabs.items(), 1):
            dest = f"worksheets/sheet{n}.xml"
            override(dest, "worksheet")
            sheets.append(f'<sheet name={quoteattr(label)} sheetId="{n}" r:id="rId{n}"/>')
            rels.append(f'<Relationship Id="rId{n}" Type="{R}/worksheet" Target="{dest}"/>')
            width = len(data[0])
            fields = [column(j+1) for j in range(width)]
            rows = []
            for i, row in enumerate(data, 1):
                if len(row) != width:
                    raise ValueError(f"Not rectangular: {label} row {i}")
                cells = []
                for col, value in zip(fields, row):
                    loc = f"{col}{i}"
                    if type(value) is int:
                        cells.append(f'<c r="{loc}"><v>{value}</v></c>')
                    elif isinstance(value, str):
                        cells.append(f'<c r="{loc}" t="inlineStr"><is><t xml:space="preserve">{escape(value)}</t></is></c>')
                    else:
                        raise TypeError(value)
                rows.append(f'<row r="{i}">{"".join(cells)}</row>')
            put("xl/" + dest, f'<worksheet xmlns="{S}"><dimension ref="A1:{fields[-1]}{len(rows)}"/>'
                f'<sheetFormatPr defaultColWidth="19" defaultRowHeight="15"/><sheetData>{"".join(rows)}</sheetData></worksheet>')
        put("xl/workbook.xml", f'<workbook xmlns="{S}" xmlns:r="{R}"><sheets>{"".join(sheets)}</sheets></workbook>')
        put("xl/_rels/workbook.xml.rels", f'<Relationships xmlns="{P}">{"".join(rels)}</Relationships>')
        put("_rels/.rels", f'<Relationships xmlns="{P}"><Relationship Id="rId1" Type="{R}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        put("[Content_Types].xml", f'<Types xmlns="{C}">{"".join(types)}</Types>')
    return out.getvalue()


def read_book(raw):
    tabs = {}
    with ZipFile(BytesIO(raw)) as book:
        links = {r.attrib["Id"]:r.attrib["Target"] for r in ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))}
        for tab in ET.fromstring(book.read("xl/workbook.xml")).iter(f"{{{S}}}sheet"):
            sheet = ET.fromstring(book.read("xl/" + links[tab.attrib[f"{{{R}}}id"]]))
            rows = []
            for i, row in enumerate(sheet.iter(f"{{{S}}}row"), 1):
                values = []
                for j, cell in enumerate(row, 1):
                    if cell.attrib['r'] != f"{column(j)}{i}":
                        raise ValueError("Unordered cell")
                    if cell.get("t") == "inlineStr":
                        values.append(cell.findtext(f"{{{S}}}is/{{{S}}}t"))
                    else:
                        values.append(int(cell.findtext(f"{{{S}}}v")))
                rows.append(values)
            tabs[tab.get("name")] = rows
    return tabs
