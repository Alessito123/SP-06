"""Build Markdown, Mermaid, SVG/PNG and editable Word manuals from versioned content.

Run with the bundled document runtime, or install docs/requirements-build.txt.
This builder never reads model binaries or writes scientific experiment results.
"""
from pathlib import Path
import html
import json
import math
import re
import textwrap

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from docs_content import DIAGRAMS, MANUALS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def font(size, bold=False):
    for candidate in [Path("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"),
                      Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")]:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default(size=size)


class Canvas:
    def __init__(self, width, height):
        self.width, self.height = width, height
        self.image = Image.new("RGB", (width, height), "white")
        self.draw = ImageDraw.Draw(self.image)
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
                    '<rect width="100%" height="100%" fill="white"/>']

    def text(self, x, y, value, size=29, bold=False, color="#1c2b35", center=True):
        lines = value.split("\n")
        for i, line in enumerate(lines):
            yy = y + i * (size + 8)
            self.draw.text((x, yy), line, font=font(size, bold), fill=color, anchor="mm" if center else "lm")
            self.svg.append(f'<text x="{x}" y="{yy + size*.34}" text-anchor="{"middle" if center else "start"}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{"bold" if bold else "normal"}" fill="{color}">{html.escape(line)}</text>')

    def box(self, x, y, width, height, label, fill="#f4f7f9"):
        self.draw.rounded_rectangle((x-width/2, y-height/2, x+width/2, y+height/2), radius=14, fill=fill, outline="#476477", width=3)
        self.svg.append(f'<rect x="{x-width/2}" y="{y-height/2}" width="{width}" height="{height}" rx="14" fill="{fill}" stroke="#476477" stroke-width="3"/>')
        self.text(x,y-(len(label.split("\n"))-1)*18,label,size=28)

    def arrow(self, a, b, label=""):
        self.draw.line([a,b],fill="#4c5d69",width=3)
        dx,dy=b[0]-a[0],b[1]-a[1];angle=math.atan2(dy,dx)
        pts=[b,(b[0]-18*math.cos(angle-.4),b[1]-18*math.sin(angle-.4)),(b[0]-18*math.cos(angle+.4),b[1]-18*math.sin(angle+.4))]
        self.draw.polygon(pts,fill="#4c5d69")
        self.svg.append(f'<path d="M {a[0]} {a[1]} L {b[0]} {b[1]}" stroke="#4c5d69" stroke-width="3" fill="none"/>')
        self.svg.append('<polygon points="'+ ' '.join(f'{x},{y}' for x,y in pts)+'" fill="#4c5d69"/>')
        if label:
            x=(a[0]+b[0])/2;y=(a[1]+b[1])/2-22
            self.text(x,y,label,size=23)

    def save(self, stem):
        self.image.save(stem.with_suffix(".png"),dpi=(300,300))
        stem.with_suffix(".svg").write_text("\n".join(self.svg+["</svg>"]),encoding="utf8")


def draw_diagram(spec):
    stem=DOCS/"diagramas"/spec["id"]
    if spec["type"]=="sequence":
        actors=spec["actors"];count=len(actors)
        c=Canvas(1900,250+len(spec["messages"])*110)
        xs=[160+i*1580/(count-1) for i in range(count)]
        mermaid=["sequenceDiagram","    autonumber"]
        for i,(x,label) in enumerate(zip(xs,actors)):
            c.box(x,80,300,105,label)
            c.draw.line((x,135,x,c.height-35),fill="#b7c3ca",width=2)
            c.svg.append(f'<line x1="{x}" y1="135" x2="{x}" y2="{c.height-35}" stroke="#b7c3ca" stroke-dasharray="8 6"/>')
            mermaid.append(f'    participant P{i} as {label}')
        for i,(a,b,label) in enumerate(spec["messages"]):
            y=200+i*110
            mermaid.append(f'    P{a}->>P{b}: {label}')
            if a==b:
                c.arrow((xs[a],y),(xs[a]+85,y));c.arrow((xs[a]+85,y),(xs[a]+85,y+35));c.arrow((xs[a]+85,y+35),(xs[a],y+35))
                label_x=min(max(xs[a],380),1500)
                c.text(label_x,y-40,"\n".join(textwrap.wrap(label,40)),size=25)
            else:
                c.arrow((xs[a],y),(xs[b],y))
                c.text((xs[a]+xs[b])/2,y-30,"\n".join(textwrap.wrap(label,64)),size=25)
    else:
        nrows=max(n[3] for n in spec["nodes"])+1
        c=Canvas(1900,120+nrows*255)
        positions={n[0]:(340+n[2]*610,120+n[3]*255) for n in spec["nodes"]}
        mermaid=["stateDiagram-v2" if spec["type"]=="state" else "flowchart TB"]
        for ident,label,_,_ in spec["nodes"]:
            ml=label.replace("\n"," / ")
            mermaid.append(f'    state "{ml}" as {ident}' if spec["type"]=="state" else f'    {ident}["{ml}"]')
        for edge in spec["edges"]:
            a,b=edge[:2];label=edge[2] if len(edge)>2 else ""
            x1,y1=positions[a];x2,y2=positions[b]
            dx,dy=x2-x1,y2-y1
            if abs(dy)>abs(dx)*.2:
                p=(x1,y1+(80 if dy>0 else -80));q=(x2,y2-(80 if dy>0 else -80))
            else:p=(x1+(250 if dx>0 else -250),y1);q=(x2-(250 if dx>0 else -250),y2)
            if spec["id"]=="08_estados_datos" and a=="E" and b=="R":
                bend=(55,p[1]);bend2=(55,q[1])
                c.arrow(p,bend);c.arrow(bend,bend2);c.arrow(bend2,q)
                c.text(220,(p[1]+q[1])/2,"corregir archivo",size=22)
            else:c.arrow(p,q,label)
            mermaid.append(f'    {a} --> {b}'+(f': {label}' if spec["type"]=="state" and label else ""))
        for ident,label,_,_ in spec["nodes"]:c.box(*positions[ident],510,160,label)
    c.save(stem)
    stem.with_suffix(".mmd").write_text("\n".join(mermaid)+"\n",encoding="utf8")


def setup_document():
    d=Document();s=d.sections[0]
    s.page_width=Inches(8.5);s.page_height=Inches(11)
    s.top_margin=s.bottom_margin=Inches(.8);s.left_margin=s.right_margin=Inches(.85)
    for name in ["Normal","Title","Subtitle","Heading 1","Heading 2","Heading 3"]:
        st=d.styles[name];st.font.name="Arial";st.font.color.rgb=RGBColor(0,0,0)
        st.font.size=Pt(11 if name=="Normal" else 16 if name=="Title" else 13 if name=="Heading 1" else 11)
        st.paragraph_format.space_after=Pt(7);st.paragraph_format.line_spacing=1.12
        if name.startswith("Heading"):st.paragraph_format.keep_with_next=True
    d.styles['Title'].font.size=Pt(20)
    d.styles['Title'].font.bold=True
    for st in d.styles:
        for border in st.element.xpath('.//w:pBdr'):border.getparent().remove(border)
    f=s.footer.paragraphs[0];f.alignment=2
    field=OxmlElement("w:fldSimple");field.set(qn("w:instr"),"PAGE");f._p.append(field)
    return d


def add_table(d, rows):
    table=d.add_table(rows=0,cols=len(rows[0]));table.autofit=True
    for i,row in enumerate(rows):
        cells=table.add_row().cells
        for cell,text in zip(cells,row):
            p=cell.paragraphs[0];r=p.add_run(text);r.font.size=Pt(9);r.bold=i==0
            p.paragraph_format.space_after=Pt(3);p.paragraph_format.space_before=Pt(3)
            p.paragraph_format.line_spacing=1.05
        pr=table.rows[-1]._tr.get_or_add_trPr();pr.append(OxmlElement("w:cantSplit"))
        if i==0:
            pr.append(OxmlElement("w:tblHeader"))
            for cell in cells:
                sh=OxmlElement("w:shd");sh.set(qn("w:fill"),"E9EEF1");cell._tc.get_or_add_tcPr().append(sh)
    return table


def add_markdown(d, text):
    lines=text.strip().splitlines();i=0;code=False
    while i<len(lines):
        line=lines[i]
        if line.startswith("```"):
            code=not code;i+=1;continue
        if line.startswith("|") and not code:
            rows=[]
            while i<len(lines) and lines[i].startswith("|"):
                vals=[x.strip() for x in lines[i].strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?",x) for x in vals):rows.append(vals)
                i+=1
            add_table(d,rows);continue
        if line.strip():
            if line.startswith("# "):d.add_heading(line[2:],1)
            elif line.startswith("## "):d.add_heading(line[3:],2)
            else:
                p=d.add_paragraph(line)
                if code:
                    p.paragraph_format.space_after=Pt(2)
                    for r in p.runs:r.font.name="Consolas";r.font.size=Pt(8)
        i+=1


def main():
    for folder in ["manuales","diagramas","entregables","evidencia"]:(DOCS/folder).mkdir(parents=True,exist_ok=True)
    catalog={"version":"2026-11-30","manuals":[],"diagrams":[]}
    for ident,text in MANUALS.items():
        path=DOCS/"manuales"/(ident+".md");path.write_text(text.strip()+"\n",encoding="utf8")
        catalog["manuals"].append({"id":ident,"title":text.strip().splitlines()[0][2:],"path":"manuales/"+path.name})
    for spec in DIAGRAMS:
        draw_diagram(spec)
        catalog["diagrams"].append({"id":spec["id"],"title":spec["title"],"note":spec["note"],"source":"diagramas/"+spec["id"]+".mmd","image":"diagramas/"+spec["id"]+".png","svg":"diagramas/"+spec["id"]+".svg"})
    (DOCS/"catalog.json").write_text(json.dumps(catalog,ensure_ascii=False,indent=2),encoding="utf8")
    index=["# Documentación integral de SP06","","Documentación de instalación, operación, pruebas y mantenimiento basada en el código. Los diagramas describen los flujos actuales; no agregan servicios ni modifican experimentos científicos.","","## Manuales"]
    index += [f'- [{x["title"]}]({x["path"]})' for x in catalog["manuals"]]
    index += ["","## Diagramas"]+[f'- [{x["title"]}]({x["source"]}) · [SVG]({x["svg"]}) · [PNG]({x["image"]})' for x in catalog["diagrams"]]
    index += ["","## Word y evidencia","[Entregables técnicos consolidados](entregables/SP06_Diagramas_y_Manuales.docx)","","Los artículos y el informe de verificación se entregan en la misma carpeta. Revisar evidencia/ antes de atribuir pruebas ejecutadas.","","Para regenerar: instalar docs/requirements-build.txt y ejecutar python tools/build_project_docs.py. El generador no ajusta modelos ni modifica science/."]
    (DOCS/"README.md").write_text("\n".join(index)+"\n",encoding="utf8")
    d=setup_document()
    d.add_paragraph("Diagramas y manuales del proyecto SP06",style="Title")
    d.add_paragraph("Arquitectura, componentes, secuencias, estados y operación del software",style="Subtitle")
    d.add_paragraph("Edición documental del 30 de noviembre de 2026")
    d.add_paragraph("Este documento reúne los entregables técnicos necesarios para comprender, instalar, usar, probar y mantener el proyecto. Separa los flujos históricos, la web de siete fases y el motor científico. Describe la implementación observada y conserva las limitaciones de la evidencia; no declara una nueva validación predictiva ni una certificación clínica.")
    d.add_paragraph("Repositorio: https://github.com/Alessito123/SP-06")
    d.add_paragraph("Referencia científica congelada: 56c31dff521ec31aff92231544ac4736dacdd381. Las fuentes editables de estos diagramas están en docs/diagramas y los manuales en docs/manuales.")
    d.add_page_break();d.add_heading("Contenido del documento",1)
    for x in catalog["manuals"]:d.add_paragraph(x["title"])
    d.add_paragraph("Anexo técnico: diez diagramas con notas de alcance y fuentes editables.")
    for text in MANUALS.values():d.add_page_break();add_markdown(d,text)
    evidence=DOCS/'evidencia/VERIFICACION.md'
    if evidence.exists():
        d.add_page_break();add_markdown(d,evidence.read_text(encoding='utf8'))
    for i,spec in enumerate(DIAGRAMS,1):
        d.add_page_break();d.add_heading(f"Diagrama {i} {spec['title']}",1)
        path=DOCS/"diagramas"/(spec["id"]+".png")
        with Image.open(path) as im:w,h=im.size
        width=min(6.65,7.2*w/h)
        d.add_picture(str(path),width=Inches(width))
        d.add_paragraph(spec["note"])
        d.add_paragraph("Fuente editable: docs/diagramas/"+spec["id"]+".mmd. Representación basada en módulos existentes, no un servicio adicional.")
    # Keep immutable numerical evidence out of the builder's output paths.
    output=DOCS/"entregables/SP06_Diagramas_y_Manuales.docx";d.save(output)
    print(str(output))


if __name__=="__main__":main()
