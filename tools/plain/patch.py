import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json,sys
def patch(slug, items, lang_dir="articles"):
    p=ROOT + f"/content/{lang_dir}/{slug}.json"; a=json.load(open(p))
    for si,bi,expect,plain in items:
        b=a['sections'][si]['blocks'][bi]
        k=[x for x in b if x!='plain'][0]
        v=b[k]; txt=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
        assert expect in txt, (slug,si,bi,expect,txt[:80])
        b['plain']=plain
    json.dump(a,open(p,'w'),ensure_ascii=False,indent=2); print(slug,'patched',len(items))
