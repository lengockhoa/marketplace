#!/usr/bin/env python3
"""Generate a Vietnamese official letter (công văn) .docx per NĐ 30/2020 layout.
Stdlib only (no python-docx needed). Usage:
  python3 make_congvan.py out.docx [--agency-parent "UBND ..."] [--agency "TÊN CƠ QUAN"] [--number "12/CV-ABC"]
      [--place "Hà Nội"] [--subject "..."] [--to "..."] [--body "para1||para2"] [--signer "GIÁM ĐỐC"] [--name "Nguyễn Văn A"]
Missing values stay as [CẦN ĐIỀN]. Never invent names/signatures.
"""
import argparse, zipfile
from xml.sax.saxutils import escape

TBD = "[CẦN ĐIỀN]"
FONT = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'

def p(text, b=False, i=False, al="left", sz=26, after=60, line=300, ind=0, keep=False):
    rpr = f'<w:rPr>{FONT}{"<w:b/>" if b else ""}{"<w:i/>" if i else ""}<w:sz w:val="{sz}"/></w:rPr>'
    ind_x = f'<w:ind w:firstLine="{ind}"/>' if ind else ""
    return (f'<w:p><w:pPr><w:jc w:val="{al}"/><w:spacing w:before="0" w:after="{after}" w:line="{line}" w:lineRule="auto"/>{ind_x}</w:pPr>'
            f'<w:r>{rpr}<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')

def cell(inner, w):
    return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/></w:tcPr>{inner}</w:tc>'

def build(a):
    parent = a.agency_parent
    left = ""
    if parent: left += p(parent.upper(), al="center", sz=24, after=0)
    left += p((a.agency or TBD).upper(), b=True, al="center", sz=24, after=0)
    left += p("―――――", al="center", sz=24, after=60)
    left += p(f"Số: {a.number or TBD}", al="center", sz=26, after=0)
    right = (p("CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", b=True, al="center", sz=26, after=0)
             + p("Độc lập - Tự do - Hạnh phúc", b=True, al="center", sz=28, after=0)
             + p("――――――――――", al="center", sz=24, after=60)
             + p(f"{a.place or TBD}, ngày … tháng … năm …", i=True, al="center", sz=28, after=0))
    tbl = ('<w:tbl><w:tblPr><w:tblW w:w="9400" w:type="dxa"/><w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="140" w:type="dxa"/><w:right w:w="140" w:type="dxa"/></w:tblCellMar></w:tblPr>'
           '<w:tblGrid><w:gridCol w:w="3900"/><w:gridCol w:w="5500"/></w:tblGrid>'
           f'<w:tr>{cell(left,3900)}{cell(right,5500)}</w:tr></w:tbl>')
    body = tbl + p("", after=120)
    body += p(f"V/v {a.subject or TBD}", al="center", sz=26, after=120)
    body += p(f"Kính gửi: {a.to or TBD}", b=True, al="center", sz=28, after=160)
    paras = (a.body or f"Căn cứ {TBD}, chúng tôi trân trọng đề nghị {TBD}.").split("||")
    for t in paras: body += p(t, al="both", sz=28, after=120, line=360, ind=567)
    body += p("Trân trọng./.", al="both", sz=28, after=120, line=360, ind=567)
    nr = p("Nơi nhận:", b=True, i=True, sz=24, after=0) + p("- Như trên;", sz=22, after=0) + p("- Lưu: VT.", sz=22, after=0)
    sg = (p((a.signer or f"{TBD} (chức vụ)").upper(), b=True, al="center", sz=28, after=0)
          + p("(Ký, ghi rõ họ tên, đóng dấu)", i=True, al="center", sz=22, after=900)
          + p(a.name or TBD, b=True, al="center", sz=28, after=0))
    body += ('<w:tbl><w:tblPr><w:tblW w:w="9400" w:type="dxa"/><w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="140" w:type="dxa"/><w:right w:w="140" w:type="dxa"/></w:tblCellMar></w:tblPr>'
             '<w:tblGrid><w:gridCol w:w="4700"/><w:gridCol w:w="4700"/></w:tblGrid>'
             f'<w:tr>{cell(nr,4700)}{cell(sg,4700)}</w:tr></w:tbl>')
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>{body}'
            '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="851" w:bottom="1134" w:left="1701" w:header="709" w:footer="709" w:gutter="0"/></w:sectPr></w:body></w:document>')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    for k in ("agency-parent", "agency", "number", "place", "subject", "to", "body", "signer", "name"):
        ap.add_argument("--" + k)
    a = ap.parse_args()
    a.agency_parent = getattr(a, "agency_parent")
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
        z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
        z.writestr("word/document.xml", build(a))
    print("wrote", a.out)

if __name__ == "__main__":
    main()
