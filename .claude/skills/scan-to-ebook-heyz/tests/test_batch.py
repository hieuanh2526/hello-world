import sys,tempfile,unittest,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from batch import process,Adapter
import fitz
class Fake:
    calls=0
    def convert(self,path,ocr): self.calls+=1; return 'Example text'
class BatchTest(unittest.TestCase):
    def test_resume(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); src=root/'test.pdf'
            with fitz.open() as d: d.new_page().insert_text((50,50),'Example'); d.save(src)
            a=Fake(); r=process(src,root/'out','PAPER',a); self.assertEqual(r['blocked'],0); process(src,root/'out','PAPER',a); self.assertEqual(a.calls,1)
    def test_block(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); src=root/'scan.pdf'
            with fitz.open() as d: d.new_page(); d.save(src)
            class Fail:
                def convert(self,path,ocr): raise RuntimeError('blocked')
            r=process(src,root/'out','LLCT',Fail()); self.assertEqual(r['blocked'],1)
if __name__=='__main__': unittest.main()
