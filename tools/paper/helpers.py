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

