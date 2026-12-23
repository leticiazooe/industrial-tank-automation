from html.parser import HTMLParser
from pathlib import Path
import re,unittest

class Inspector(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.pages=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if 'id' in d:self.ids.append(d['id'])
        if 'data-page' in d:self.pages.append(d['data-page'])

class FrontendTest(unittest.TestCase):
    def test_referencias_dom(self):
        base=Path(__file__).parents[1]/"06-hmi"/"web"
        inspector=Inspector()
        inspector.feed((base/"index.html").read_text())
        self.assertEqual(len(inspector.ids),len(set(inspector.ids)))
        js=(base/"app.js").read_text()
        refs=re.findall(r"\$\(['\"]([\w-]+)['\"]\)",js)
        self.assertTrue(set(refs)<=set(inspector.ids))
        self.assertTrue(set(inspector.pages)<=set(inspector.ids))
