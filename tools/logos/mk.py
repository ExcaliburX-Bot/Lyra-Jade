"""把 site/assets/logos/*.svg 打包成 site/assets/logos.js：页面加载时插入一份隐藏的 <svg> 符号表，
专题处用 <svg><use href="#lg-<专题>"/></svg> 引用。单色标志用 currentColor，会跟随文字颜色（深色模式下变浅）。
来源和许可见 site/assets/logos/NOTICE.md。用法：python3 tools/logos/mk.py"""
import os, re, json, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
syms = []
for f in sorted(glob.glob(os.path.join(ROOT, "site/assets/logos/*.svg"))):
    k = os.path.basename(f)[:-4]
    s = open(f).read()
    head = re.search(r"<svg([^>]*)>", s).group(1)
    vb = re.search(r'viewBox="([^"]+)"', head).group(1)
    attrs = " ".join(m.group(0) for m in re.finditer(r'(fill|fill-rule)="[^"]*"', head))
    body = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1)
    body = re.sub(r"<title>.*?</title>", "", body).strip()
    body = re.sub(r"\s+", " ", body)
    syms.append(f'<symbol id="lg-{k}" viewBox="{vb}"><g {attrs}>{body}</g></symbol>' if attrs else f'<symbol id="lg-{k}" viewBox="{vb}">{body}</symbol>')
sprite = '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden">' + "".join(syms) + "</svg>"
js = ("/* 专题标志的符号表。由 tools/logos/mk.py 从 site/assets/logos/*.svg 生成，不要手改。\n"
      "   标志的商标和版权归各自公司所有，来源与许可见 site/assets/logos/NOTICE.md。 */\n"
      f"document.body.insertAdjacentHTML(\"afterbegin\",{json.dumps(sprite, ensure_ascii=False)});\n")
open(os.path.join(ROOT, "site/assets/logos.js"), "w").write(js)
print(f"logos.js：{len(syms)} 个标志，{len(js)} 字节")
