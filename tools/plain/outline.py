import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json,sys
a=json.load(open(ROOT + f"/content/articles/{sys.argv[1]}.json"))
for si,s in enumerate(a['sections']):
    print(f"## {si} {s['h']}")
    for bi,b in enumerate(s['blocks']):
        k=[x for x in b if x!='plain'][0]; v=b[k]
        if k=='p': t=v[:110]
        elif k=='list': t=' | '.join(x[:50] for x in v)[:160]
        elif k=='formula': t=v['expr'].replace('\n',' / ')[:160]
        elif k=='fig': t=f"[{v.get('type')}] {v.get('title','')} — {v.get('subtitle','')[:60]}"
        elif k=='callout': t=f"({v['kind']}) {v.get('title','')}: {(v.get('text') or '')[:80]}"
        elif k=='quiz': t=v['q'][:80]
        else: t=''
        print(f"  {bi} {k}{' *' if 'plain' in b else ''}: {t}")
