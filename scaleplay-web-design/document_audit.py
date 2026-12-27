"""Inspect PDF text spans or PowerPoint text boxes. All geometry is in points."""
from collections import Counter, defaultdict
from statistics import median


def pdf(path, folder):
    import pymupdf as fitz
    with fitz.open(path) as doc:
        for i, page in enumerate(doc, 1):
            page.get_pixmap(matrix=fitz.Matrix(1, 1)).save(str(folder / f"page-{i}.png"))
            rows = []
            for block in page.get_text("dict", flags=fitz.TEXTFLAGS_DICT & ~fitz.TEXT_PRESERVE_IMAGES,
                                       clip=fitz.INFINITE_RECT())["blocks"]:
                for line in block.get("lines", []):
                    for s in line["spans"]:
                        if not s["text"].strip():
                            continue
                        box = fitz.Rect(s["bbox"]) * page.rotation_matrix
                        rows.append((tuple(box), s["font"].split("+")[-1], round(s["size"],1),
                                     str(s["flags"]), None))
            yield page.rect.width, page.rect.height, rows, []


def pptx(path, folder):
    from pptx import Presentation
    prs = Presentation(str(path))
    for slide in prs.slides:
        rows, notes = [], []
        for shape in slide.shapes:
            if not shape.has_text_frame:
                if shape.has_table or hasattr(shape, "shapes"):
                    notes.append("Check group or table in rendered export")
                continue
            if not shape.text.strip():
                continue
            if shape.rotation:
                notes.append("Check rotated text in rendered export")
            x, y, w, h = [v.pt for v in (shape.left,shape.top,shape.width,shape.height)]
            frame = shape.text_frame
            styles = Counter()
            height = 0
            for p in frame.paragraphs:
                sizes = []
                for run in p.runs:
                    font = run.font
                    size = font.size or p.font.size
                    face = font.name or p.font.name
                    if not face or not size:
                        notes.append("Inherited font or size requires rendered review")
                    pt = round(size.pt,1) if size else 0
                    sizes.append(pt)
                    styles[(face or "inherited", pt, str(font.bold))] += len(run.text)
                height += max(sizes, default=0)
            style = styles.most_common(1)[0][0] if styles else ("inherited",0,"None")
            room = h - frame.margin_top.pt - frame.margin_bottom.pt
            rows.append(((x,y,x+w,y+h), *style, height > room + 1))
        yield prs.slide_width.pt, prs.slide_height.pt, rows, notes


def audit(path, folder):
    reader = {".pdf":pdf, ".pptx":pptx}.get(path.suffix.lower())
    if not reader:
        raise ValueError("Expected a PDF or PPTX")
    report, slots = {}, defaultdict(list)
    for number, (w,h,rows,notes) in enumerate(reader(path,folder),1):
        key = str(number)
        issues = []
        report[key] = dict(issues=issues, metrics=dict(width=w,height=h,items=len(rows),
                           fonts=sorted({r[1] for r in rows}),sizes=sorted({r[2] for r in rows})),
                           manual=sorted(set(notes)))
        def flag(kind, where, detail):
            issues.append(dict(kind=kind,where=where,detail=detail,level="review"))
        if not rows:
            flag("no-text","page","No editable text detected. Inspect manually.")
        counts = Counter(round(row[0][1]/h*25) for row in rows)
        for index,(box,font,size,weight,overflow) in enumerate(rows):
            x,y,right,bottom = box
            loc = f"item {index+1} at {x:.1f},{y:.1f}"
            if min(x,y,w-right,h-bottom)<-1:
                flag("outside-page",loc,"Text or frame beyond page")
            if overflow:
                flag("estimated-overflow",loc,"Paragraph sizes exceed available frame height")
            band = round(y/h*25)
            if counts[band] == 1:
                slots[(round(w),round(h),band)].append((key,loc,x,y,(font,size,weight)))
        ordered = sorted(enumerate(rows,1),key=lambda item:item[1][0][1])
        for pos,(i,a) in enumerate(ordered):
            x,y,r,b = a[0]
            for j,c in ordered[pos+1:]:
                X,Y,R,B = c[0]
                if Y >= b+12:
                    break
                if min(r,R)-max(x,X) < 3:
                    continue
                if min(b,B)-Y > .25*min(b-y,B-Y):
                    flag("overlap",f"items {i},{j}","Intersecting text bounds")
                elif 0 <= Y-b < 2 and reader is pptx:
                    flag("tight-gap",f"items {i},{j}","Less than 2pt between frames")
    if not report:
        raise ValueError("No pages")
    for group in slots.values():
        if len(group)<2:
            continue
        styles = Counter(r[4] for r in group)
        normal, n = styles.most_common(1)[0]
        left, top = (median(r[i] for r in group) for i in (2,3))
        for key,loc,x,y,style in group:
            def add(kind,detail):
                report[key]["issues"].append(dict(kind=kind,where=loc,detail=detail,level="review"))
            if style!=normal:
                add("style-variation",f"{style} vs {normal} in same vertical band")
            if 2 < abs(x-left) < 32:
                add("alignment",f"Left edge {x-left:+.1f}pt from median")
            if 2 < abs(y-top) < 24:
                add("spacing",f"Top edge {y-top:+.1f}pt from median")
    return report
