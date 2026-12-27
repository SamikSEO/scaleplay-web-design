"""Run from the repository with the optional Python dependencies installed."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import pymupdf
from pptx import Presentation
from pptx.util import Pt

SKILL = Path(__file__).resolve().parent / 'scaleplay-web-design'


class Check(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)

    def cli(self, *args, code=0):
        p = subprocess.run([sys.executable, str(SKILL / "design.py"), *args],
                           cwd=self.path, capture_output=True, text=True,
                           env=dict(os.environ, HOME=str(self.path), USERPROFILE=str(self.path)) if args[0]=="client" else None)
        self.assertEqual(p.returncode, code, p.stderr)
        if code and args[0]=="web":
            self.assertFalse(p.stderr,p.stderr)
        return p.stdout

    def findings(self, name):
        report = json.loads((self.path / name / "report.json").read_text())
        return {issue["kind"] for entry in report.values() for issue in entry["issues"]}

    def test_memory(self):
        self.cli("client","atlas","--preset","saas")
        self.cli("client","atlas","--preset","finance",code=1)
        self.assertIn("saas",self.cli("client","atlas"))
        self.cli("client","../escape","--preset","finance",code=1)

    def test_catalog_and_export(self):
        self.assertEqual(self.cli("resources").count("https://"), 9)
        self.assertIn("Kubai", self.cli("resources","motion"))
        self.cli("client","atlas","--preset","creator")
        self.cli("client","atlas","--export","DESIGN.md",code=1)
        profile=self.path / ".scaleplay/clients/atlas.json"
        draft=json.loads(profile.read_text())
        draft["approved"]=True
        profile.write_text(json.dumps(draft))
        self.cli("client","atlas","--export","DESIGN.md")
        self.assertIn("#FAF5E9",(self.path/"DESIGN.md").read_text())
        self.cli("client","atlas","--export","DESIGN.md",code=1)

    def test_document(self):
        pdf = pymupdf.open()
        deck = Presentation()
        for i in range(3):
            page = pdf.new_page()
            slide = deck.slides.add_slide(deck.slide_layouts[6])
            x, y, size = (58,106,24) if i==2 else (50,100,18)
            page.insert_text((x,y), "Studio", fontsize=size)
            def box(left, top, height):
                s = slide.shapes.add_textbox(Pt(left),Pt(top),Pt(240),Pt(height))
                s.text = "Studio"
                f = s.text_frame.paragraphs[0].runs[0].font
                f.name = "Arial"
                f.size = Pt(size)
            box(x,y,40)
            if i==0:
                box(680,300,6)
                page.insert_text((580,300),"Outside",fontsize=18)
            if i==1:
                box(80,107,30)
                page.insert_text((60,103),"Overlap",fontsize=18)
        pdf.save(str(self.path / 'check.pdf'))
        pdf.close()
        deck.save(str(self.path / 'check.pptx'))
        for ext in ("pdf","pptx"):
            self.cli("document","check."+ext,"--out",ext)
            self.assertTrue({"style-variation","overlap","outside-page","alignment"} <= self.findings(ext),
                            self.findings(ext))
        self.assertIn("estimated-overflow", self.findings("pptx"))
        self.assertIn("spacing", self.findings("pptx"))
        self.assertEqual(len(list((self.path / "pdf").glob("*.png"))),3)

    def test_browser(self):
        bad = "<style>p{position:absolute;top:0}section{background:linear-gradient(red,blue);border-radius:12px}</style>"
        bad += "<p>First</p><p>Second</p><div style='color:#bbb;width:800px'>Contrast</div>"
        bad += "<section><h2>Work</h2><div>One</div></section>" * 3
        opts = ["--channel",os.environ["SP_BROWSER"]] if os.getenv("SP_BROWSER") else []
        for name,html in (("before",bad),("after","<h1>Portfolio</h1>")):
            (self.path / 'index.html').write_text(html)
            self.cli("web","index.html","--out",name,"--strict","--widths","390","--wait","10",
                     *opts,code=int(name=="before"))
            self.assertTrue((self.path/name/"390-reduce.png").is_file())
        self.assertTrue({"contrast","horizontal-scroll","text-overlap","card-grid","gradient-reuse",
                         "repeated-layout","predictable-sequence"} <= self.findings("before"),self.findings("before"))
        diff = json.loads(self.cli("compare","before/report.json","after/report.json"))
        self.assertTrue(diff["removed"])
        self.assertFalse(diff["added"])


if __name__ == "__main__":
    unittest.main()
