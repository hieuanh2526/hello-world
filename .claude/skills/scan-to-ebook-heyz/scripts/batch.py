import argparse, hashlib, json, os, shutil, tempfile
from pathlib import Path

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,obj):
    tmp=p.with_suffix(p.suffix+'.tmp'); tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8'); tmp.replace(p)
class Adapter:
    def __init__(self, allow_remote, limit): self.allow_remote=allow_remote; self.limit=limit; self.calls=0
    def convert(self,path,ocr):
        from markitdown import MarkItDown
        if ocr:
            if not self.allow_remote: raise RuntimeError('Remote OCR not authorized')
            if self.calls>=self.limit: raise RuntimeError('OCR page budget exhausted')
            from importlib.metadata import version
            version('markitdown-ocr')
            from openai import OpenAI
            model=os.environ.get('HEYZ01_VISION_MODEL')
            if not model or not os.environ.get('OPENAI_API_KEY'): raise RuntimeError('Missing Vision model or API key')
            self.calls+=1
            engine=MarkItDown(enable_plugins=True,llm_client=OpenAI(),llm_model=model)
        else: engine=MarkItDown(enable_plugins=False)
        result=engine.convert(str(path)); text=result.markdown
        if not text or not text.strip(): raise RuntimeError('Empty conversion; review source')
        return text

def process(src,out,profile,adapter):
    import fitz
    key=digest(src); root=out/(src.stem+'-'+key[:16]+'-'+profile); root.mkdir(parents=True,exist_ok=True)
    for d in ('pages','evidence'): (root/d).mkdir(exist_ok=True)
    original=root/('source'+src.suffix.lower())
    if not original.exists(): shutil.copy2(src,original)
    if digest(original)!=key: raise RuntimeError('Source hash mismatch')
    state=root/'checkpoint.json'; previous=json.loads(state.read_text()) if state.exists() else {}; records=[]
    doc=fitz.open(src) if src.suffix.lower()=='.pdf' else None
    try:
        for i in range(1,(len(doc) if doc is not None else 1)+1):
            md=root/'pages'/f'{i:06}.md'; ev=root/'evidence'/f'{i:06}.png'; old=previous.get(str(i),{})
            if old.get('status')=='DRAFT' and md.exists() and ev.exists() and digest(md)==old.get('markdown_sha256') and digest(ev)==old.get('evidence_sha256'):
                records.append(old); continue
            rec={'pdf_page':i,'printed_page':None,'status':'BLOCKED'}
            try:
                with tempfile.TemporaryDirectory() as td:
                    if doc is not None:
                        page=doc[i-1]; page.get_pixmap(dpi=300).save(ev)
                        # Mixed/image-bearing pages require visual review; route conservatively to OCR.
                        ocr=not page.get_text().strip() or bool(page.get_images())
                        if ocr: target=ev
                        else:
                            target=Path(td)/'page.pdf'
                            with fitz.open() as single: single.insert_pdf(doc,from_page=i-1,to_page=i-1); single.save(target)
                    else:
                        from PIL import Image
                        with Image.open(src) as im:
                            if getattr(im,'n_frames',1)!=1: raise RuntimeError('Multi-frame image requires splitting')
                            im.convert('RGB').save(ev)
                        target=ev; ocr=True
                    text=adapter.convert(target,ocr); md.write_text(text,encoding='utf-8')
                    rec.update(status='DRAFT',engine='plugin-enabled' if ocr else 'markitdown',markdown=str(md.relative_to(root)),markdown_sha256=digest(md),evidence=str(ev.relative_to(root)),evidence_sha256=digest(ev),kind='content')
            except Exception as e: rec['error']=type(e).__name__+': '+str(e)[:300]
            records.append(rec); previous[str(i)]=rec; save(state,previous)
    finally:
        if doc is not None: doc.close()
    save(root/'source_manifest.json',{'source':original.name,'sha256':key,'profile':profile,'page_count':len(records),'pages':records,'status':'DRAFT' if all(r['status']=='DRAFT' for r in records) else 'BLOCKED'})
    save(root/'findings.json',[{'status':'open','page':r['pdf_page'],'reason':r.get('error','Independent visual review required')} for r in records])
    (root/'master.draft.md').write_text('\n\n'.join(f"<!-- source-page: {r['pdf_page']} -->\n"+((root/r['markdown']).read_text() if r['status']=='DRAFT' else '⟦UNCERTAIN: conversion blocked⟧') for r in records),encoding='utf-8')
    return {'source':str(src),'package':str(root),'blocked':sum(r['status']!='DRAFT' for r in records)}

def main():
    p=argparse.ArgumentParser(); p.add_argument('input',type=Path); p.add_argument('output',type=Path); p.add_argument('--profile',choices=['LLCT','MEGA','MONO','PAPER'],required=True); p.add_argument('--allow-remote-ocr',action='store_true'); p.add_argument('--max-ocr-pages',type=int,default=100); a=p.parse_args()
    if a.max_ocr_pages<0: p.error('Negative budget')
    inp=a.input.resolve(); out=a.output.resolve(); out.mkdir(parents=True,exist_ok=True)
    if inp.is_dir() and out.is_relative_to(inp): p.error('Output must be outside input directory')
    files=[inp] if inp.is_file() else sorted(x for x in inp.rglob('*') if x.is_file() and x.suffix.lower() in ('.pdf','.png','.jpg','.jpeg','.tif','.tiff'))
    adapter=Adapter(a.allow_remote_ocr,a.max_ocr_pages); results=[]
    for src in files:
        try: results.append(process(src,out,a.profile,adapter))
        except Exception as e: results.append({'source':str(src),'blocked':1,'error':str(e)[:300]})
    save(out/'batch_report.json',{'results':results,'ocr_attempts':adapter.calls,'certification':'NOT_GRANTED'}); return int(not results or any(r['blocked'] for r in results))
if __name__=='__main__': raise SystemExit(main())
