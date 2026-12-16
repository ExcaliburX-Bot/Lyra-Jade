"""教程系列「FDE：把 AI 落地到业务里」第三批：第 9–12 课（专业）。
运行：python3 tools/tutorial/mk_fde_3.py → content/articles/tut-fde-*.json"""
import json
from fde_common import *  # noqa: F401,F403
from fde_l9_l12 import L9, L10, L11, L12

for a in (L9, L10, L11, L12):
    json.dump(a, open(os.path.join(ROOT, "content/articles", a["slug"] + ".json"), "w"), ensure_ascii=False, indent=2)
    print("ok", a["slug"], len(a["title"]), len(a["summary"]), len(a["ai_summary"].replace(" ", "")))
