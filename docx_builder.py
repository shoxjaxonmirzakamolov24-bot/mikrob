# -*- coding: utf-8 -*-
"""Minimal DOCX generator using only the Python standard library.

Builds a valid .docx (Office Open XML) file from a list of (style, text)
blocks. Supported styles: 'title', 'h1', 'h2', 'h3', 'normal', 'bullet', 'qnum'.
"""
import zipfile
from xml.sax.saxutils import escape


def _run(text, bold=False, italic=False, size=None, color=None):
    rpr = "<w:rPr>"
    if bold:
        rpr += "<w:b/>"
    if italic:
        rpr += "<w:i/>"
    if color:
        rpr += '<w:color w:val="%s"/>' % color
    if size:
        rpr += '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (size, size)
    rpr += "</w:rPr>"
    return '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, escape(text))


def _para(content, style=None, spacing_before=0, spacing_after=120,
          numId=None, ilvl=0, jc=None):
    ppr = "<w:pPr>"
    if style:
        ppr += '<w:pStyle w:val="%s"/>' % style
    if numId is not None:
        ppr += '<w:numPr><w:ilvl w:val="%d"/><w:numId w:val="%d"/></w:numPr>' % (ilvl, numId)
    ppr += '<w:spacing w:before="%d" w:after="%d" w:line="276" w:lineRule="auto"/>' % (
        spacing_before, spacing_after)
    if jc:
        ppr += '<w:jc w:val="%s"/>' % jc
    ppr += "</w:pPr>"
    return "<w:p>%s%s</w:p>" % (ppr, content)


def build_paragraph(style, text):
    if style == "title":
        return _para(_run(text, bold=True, size=40, color="1F3864"),
                     spacing_before=0, spacing_after=240, jc="center")
    if style == "subtitle":
        return _para(_run(text, italic=True, size=24, color="595959"),
                     spacing_after=360, jc="center")
    if style == "h1":
        return _para(_run(text, bold=True, size=32, color="1F3864"),
                     spacing_before=240, spacing_after=120)
    if style == "h2":
        return _para(_run(text, bold=True, size=26, color="2E5496"),
                     spacing_before=160, spacing_after=80)
    if style == "qnum":
        return _para(_run(text, bold=True, size=24, color="000000"),
                     spacing_before=140, spacing_after=40)
    if style == "label":
        return _para(_run(text, bold=True, italic=True, size=22, color="C00000"),
                     spacing_before=20, spacing_after=20)
    if style == "question":
        return _para(_run(text, bold=True, size=22, color="1F3864"),
                     spacing_before=60, spacing_after=20)
    if style == "bullet":
        return _para(_run(text, size=22), numId=1, spacing_after=40)
    if style == "answer":
        # Bold "Javob:" prefix then normal text
        if text.startswith("Javob:"):
            rest = text[len("Javob:"):]
            content = _run("Javob:", bold=True, size=22, color="375623") + _run(rest, size=22)
            return _para(content, spacing_after=80)
        return _para(_run(text, size=22), spacing_after=80)
    # normal
    return _para(_run(text, size=22), spacing_after=80)


def build_docx(blocks, out_path):
    body = "".join(build_paragraph(style, text) for style, text in blocks)
    body += ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
             '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1418" '
             'w:header="709" w:footer="709" w:gutter="0"/></w:sectPr>')

    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:body>%s</w:body></w:document>' % body)

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
        '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
        '</Types>')

    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        '</Relationships>')

    doc_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
        '</Relationships>')

    styles_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:docDefaults><w:rPrDefault><w:rPr>'
        '<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>'
        '<w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="en-US"/>'
        '</w:rPr></w:rPrDefault></w:docDefaults>'
        '<w:style w:type="paragraph" w:default="1" w:styleId="Normal">'
        '<w:name w:val="Normal"/></w:style>'
        '</w:styles>')

    numbering_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:abstractNum w:abstractNumId="0">'
        '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/>'
        '<w:lvlText w:val="&#8226;"/><w:lvlJc w:val="left"/>'
        '<w:pPr><w:ind w:left="567" w:hanging="284"/></w:pPr>'
        '<w:rPr><w:rFonts w:ascii="Symbol" w:hAnsi="Symbol"/></w:rPr></w:lvl>'
        '</w:abstractNum>'
        '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>'
        '</w:numbering>')

    core_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/">'
        '<dc:title>Mikrobiologiya, virusologiya, immunologiya - Imtihon savollariga javoblar</dc:title>'
        '<dc:creator>Attestatsiya</dc:creator></cp:coreProperties>')

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", document_xml)
        z.writestr("word/_rels/document.xml.rels", doc_rels)
        z.writestr("word/styles.xml", styles_xml)
        z.writestr("word/numbering.xml", numbering_xml)
        z.writestr("docProps/core.xml", core_xml)
    return out_path
