import os as _os, sys as _sys
ROOT = _os.environ.get("LYRA_ROOT") or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import json
U = "https://arxiv.org/abs/2101.03961"

def P(t): return {"p": t}
def LI(*t): return {"list": list(t)}
def CO(kind, title, text=None, lst=None):
    c = {"kind": kind, "title": title}
    if text: c["text"] = text
    if lst: c["list"] = lst
    return {"callout": c}
def FX(expr, parts, note=None):
    f = {"expr": expr, "parts": [{"sym": a, "desc": b} for a, b in parts]}
    if note: f["note"] = note
    return {"formula": f}
def QZ(q, options, answer, why): return {"quiz": {"q": q, "options": options, "answer": answer, "why": why}}
def FIG(**f): return {"fig": f}


def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b
def SAY(*items): return {"say": {"title": "本站写的示例，【】里换成你自己的", "items": [{"when": w, "text": t} for w, t in items]}}
def TABLE(title, subtitle, columns, rows): return FIG(type="table", title=title, subtitle=subtitle, columns=columns, rows=rows)

def write_paper(slug, org, date, title, summary, ai_summary, brief, paper, cover, sections, more, note, claims):
    """把一篇论文精读写进 content/articles。claims：(说明, 数值, 原文, 文中写法[, 出处网址])，不写网址就用论文 PDF。"""
    import re
    U = "https://arxiv.org/abs/" + paper["arxiv"]; PF = "https://arxiv.org/pdf/" + paper["arxiv"]
    a = {"slug": slug, "category": "paper", "publisher": org, "date": date, "title": title, "summary": summary, "ai_summary": ai_summary, "brief": brief,
         "paper": {**paper, "url": U}, "cover": cover, "sections": sections,
         "sources": {"main": {"title": paper["title"], "publisher": org, "date": date, "url": U}, "more": [{"label": l, "url": u} for l, u in more], "note": note},
         "claims": [{"text": c[0], "value": c[1], "source_url": c[4] if len(c) > 4 else PF, "quote": c[2], "as_written": c[3]} for c in claims],
         "status": "published", "verified": False, "pipeline": {"tier": "primary", "writer": "论文精读"}}
    json.dump(a, open(ROOT + f"/content/articles/{slug}.json", "w"), ensure_ascii=False, indent=2)
    n = lambda s: len([c for c in s if not c.isspace()])
    print("ok", slug, "摘要", len(summary), "总结", n(ai_summary), "标题", len(title), "封面", len(cover["headline"]), len(cover["highlight"]),
          "汉字", len("".join(re.findall(r"[\u4e00-\u9fff]", json.dumps(sections, ensure_ascii=False)))))
