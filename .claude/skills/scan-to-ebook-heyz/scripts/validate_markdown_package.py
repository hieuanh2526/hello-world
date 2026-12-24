import json, sys, hashlib
from pathlib import Path

def validate(root):
    root=Path(root).resolve(); errors=[]
    def load(name):
        try: return json.loads((root/name).read_text(encoding='utf-8'))
        except Exception as e: errors.append(f'{name}: {e}'); return None
    def check_file(path, digest):
        try:
            p=(root/path).resolve()
            if not p.is_relative_to(root) or not p.is_file(): raise ValueError('missing or outside package')
            if hashlib.sha256(p.read_bytes()).hexdigest()!=digest: raise ValueError('hash mismatch')
        except Exception as e: errors.append(f'{path}: {e}')
    m=load('source_manifest.json'); f=load('findings.json')
    if not isinstance(m,dict): return errors+['invalid manifest']
    check_file(m.get('source',''),m.get('sha256',''))
    pages=m.get('pages',[]); n=m.get('page_count')
    if not isinstance(n,int) or n<1 or not isinstance(pages,list) or len(pages)!=n: return errors+['page count mismatch']
    for i,p in enumerate(pages,1):
        if p.get('pdf_page')!=i or 'printed_page' not in p: errors.append(f'page {i}: mapping missing or out of order')
        for k in ('evidence','markdown'): check_file(p.get(k,''),p.get(k+'_sha256',''))
        if p.get('kind') not in ('blank','content'): errors.append(f'page {i}: kind missing')
        try:
            q=(root/p['markdown']).resolve()
            if q.is_relative_to(root):
                s=q.read_text(encoding='utf-8')
                if '⟦UNCERTAIN:' in s or (p.get('kind')=='content' and not s.strip()): errors.append(f'page {i}: unresolved or empty')
        except Exception: errors.append(f'page {i}: unreadable markdown')
    if not isinstance(f,list) or any(not isinstance(x,dict) or x.get('status')!='resolved' or not x.get('evidence') for x in f): errors.append('unresolved or invalid findings')
    return errors
if __name__=='__main__':
    try: errors=validate(sys.argv[1])
    except Exception as e: errors=[str(e)]
    print(json.dumps({'structural_preflight':'BLOCKED' if errors else 'PASS','certification':'NOT_GRANTED','errors':errors},ensure_ascii=False,indent=2)); sys.exit(bool(errors))
