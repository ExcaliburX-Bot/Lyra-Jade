"""教程系列「FDE：把 AI 落地到业务里」的公共部分：来源、事实清单写法、文章外壳。
依据 OpenAI、Anthropic 的官方文章和招聘说明，The Pragmatic Engineer、a16z 的长文，McKinsey 的调研、哈佛商学院的实验，
OWASP 的风险清单和《生成式人工智能服务管理暂行办法》重写。课里的分级、打分表、模板、例子都是本站写的示意。"""
import os, sys
ROOT = os.environ.get("LYRA_ROOT") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "paper"))
from helpers import P, LI, CO, QZ, FIG  # noqa: F401

OAI_FDE = "https://openai.com/index/forward-deployed-engineering-means/"
OAI_JOB = "https://openai.com/careers/forward-deployed-engineer-(fde)-sf/"
PE = "https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers"
A16Z = "https://a16z.com/services-led-growth/"
UC = "https://openai.com/business/guides-and-resources/identifying-and-scaling-ai-use-cases/"
MCK = "https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai"
HBS = "https://www.hbs.edu/faculty/Pages/item.aspx?num=64700"
BEA = "https://www.anthropic.com/engineering/building-effective-agents"
EVAL = "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents"
HAMEL = "https://hamel.dev/blog/posts/evals/"
OWASP = "https://genai.owasp.org/llm-top-10/"
CAC = "https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm"

SRC = {
 OAI_FDE: {"title": "What FDE means at OpenAI", "publisher": "OpenAI", "date": "2026-10-22", "url": OAI_FDE},
 PE: {"title": "What are Forward Deployed Engineers, and why are they so in demand?", "publisher": "The Pragmatic Engineer", "date": "2025-08-12", "url": PE},
 UC: {"title": "Identifying and scaling AI use cases", "publisher": "OpenAI", "date": "2026-12-16", "url": UC},
 HBS: {"title": "Navigating the Jagged Technological Frontier", "publisher": "Harvard Business School", "date": "2023-09-22", "url": HBS},
 BEA: {"title": "Building effective agents", "publisher": "Anthropic", "date": "2024-12-19", "url": BEA},
 EVAL: {"title": "Demystifying evals for AI agents", "publisher": "Anthropic", "date": "2026-01-09", "url": EVAL},
 OWASP: {"title": "2025 Top 10 Risk & Mitigations for LLMs and Gen AI Apps", "publisher": "OWASP", "date": "2025-03-12", "url": OWASP},
 MCK: {"title": "The state of AI in 2026: On the road to ROI", "publisher": "McKinsey", "date": "2026-08-25", "url": MCK},
}
LBL = {OAI_FDE: "OpenAI：What FDE means at OpenAI（2026 年 10 月）", OAI_JOB: "OpenAI：Forward Deployed Engineer (FDE) 招聘说明",
       PE: "The Pragmatic Engineer：What are Forward Deployed Engineers", A16Z: "a16z：Trading Margin for Moat",
       UC: "OpenAI：Identifying and scaling AI use cases", MCK: "McKinsey：The state of AI in 2026",
       HBS: "哈佛商学院：Navigating the Jagged Technological Frontier", BEA: "Anthropic：Building effective agents",
       EVAL: "Anthropic：Demystifying evals for AI agents", HAMEL: "Hamel Husain：Your AI Product Needs Evals",
       OWASP: "OWASP：LLM 与生成式 AI 应用十大风险（2025）", CAC: "国家网信办等：生成式人工智能服务管理暂行办法"}
COI = "利益相关说明：本课引用了 Anthropic 的文章和招聘说明；本站由 Anthropic 的 Claude 参与整理。我们同时对照了 OpenAI 等其他公司的材料，讲的方法不依赖哪一家的模型。"
BASE_NOTE = "课里的分级、打分表、模板和例子（客户投诉处理等）都是本站写的示意，换成你自己的业务即可；它们不是哪家公司或哪个培训的官方标准。文中引用的数字都来自列出的原文（核对于 2026-12-16）。"

def claim(text, value, url, quote, as_written):
    return {"text": text, "value": value, "source_url": url, "quote": quote, "as_written": as_written}

def PL(b, title, text, pic=None):
    b["plain"] = {"title": title, "text": text, **({"pic": pic} if pic else {})}
    return b

def art(slug, title, summary, ai, brief, sections, claims, main, more, level, mins=16, coi=False, note_extra=""):
    return {"slug": slug, "category": "tutorial", "publisher": "OpenAI · Anthropic · 业界实践", "date": "2026-12-16",
            "title": title, "summary": summary, "ai_summary": ai, "brief": brief, "readMinutes": mins,
            "tutorial": {"series": "fde", "level": level},
            "sections": sections,
            "sources": {"main": SRC[main], "more": [{"label": LBL[u], "url": u} for u in more],
                        "note": BASE_NOTE + note_extra + (" " + COI if coi else "")},
            "claims": claims, "status": "published", "verified": False, "pipeline": {"tier": "official", "writer": "教程"}}
