"""生成 content/glossary.json（概念小词典）。改词条改 terms.py，改「在哪学」改下面的 WHERE，然后重跑：
python3 tools/glossary/mk_glossary.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from terms import GROUPS, T

# 每个词在哪几课（lessons）、哪几篇论文精读（papers）里讲得最透：按正文出现次数找候选，再人工挑
WHERE = {
 "token": (["tut-code-context", "tut-code-cost-effect"], ["bpe-neural-machine-translation-of-rare-words-with-subword-units"]),
 "context-window": (["tut-code-context"], []),
 "transformer": ([], ["attention-is-all-you-need", "bahdanau-attention-neural-machine-translation-align-and-translate", "flashattention-fast-memory-efficient-exact-attention-io-awareness"]),
 "pretraining": ([], ["gpt-1-improving-language-understanding-by-generative-pre-training", "bert-pretraining-deep-bidirectional-transformers", "scaling-laws-for-neural-language-models"]),
 "fine-tuning": ([], ["lora-low-rank-adaptation", "flan-finetuned-language-models-are-zero-shot-learners", "qlora"]),
 "rlhf": ([], ["instructgpt-training-language-models-to-follow-instructions", "deep-rl-from-human-preferences", "dpo-direct-preference-optimization"]),
 "reasoning-model": ([], ["chain-of-thought-prompting", "deepseek-r1-incentivizing-reasoning-via-reinforcement-learning", "s1-simple-test-time-scaling"]),
 "hallucination": ([], ["retrieval-augmented-generation", "react-reasoning-and-acting"]),
 "temperature": ([], ["codex-evaluating-large-language-models-trained-on-code", "knowledge-distillation"]),
 "multimodal": ([], ["clip-learning-transferable-visual-models", "llava-visual-instruction-tuning", "gemini-a-family-of-highly-capable-multimodal-models"]),
 "embedding": ([], ["word2vec-efficient-estimation-of-word-representations", "sentence-bert", "dense-passage-retrieval"]),
 "moe": ([], ["sparsely-gated-mixture-of-experts-outrageously-large-neural-networks", "mixtral-of-experts", "deepseekmoe"]),
 "diffusion": ([], ["ddpm-denoising-diffusion-probabilistic-models", "latent-diffusion-high-resolution-image-synthesis", "dit-scalable-diffusion-models-with-transformers"]),
 "prompt": (["tut-image-prompt-scene", "tut-code-first-project", "tut-video-one-shot"], ["gpt-2-language-models-are-unsupervised-multitask-learners"]),
 "system-prompt": (["tut-code-agents-md"], []),
 "few-shot": ([], ["gpt3-language-models-are-few-shot-learners", "large-language-models-are-zero-shot-reasoners"]),
 "context-engineering": (["tut-code-context", "tut-fde-context"], []),
 "context-rot": (["tut-code-context", "tut-fde-context"], []),
 "prompt-caching": (["tut-code-context", "tut-fde-context", "tut-code-cost-effect"], []),
 "rag": (["tut-fde-context"], ["retrieval-augmented-generation", "dense-passage-retrieval"]),
 "agent": (["tut-code-tools-map", "tut-code-parallel", "tut-fde-tools"], ["react-reasoning-and-acting", "swe-agent"]),
 "tool-use": (["tut-fde-tools"], ["toolformer", "react-reasoning-and-acting"]),
 "mcp": (["tut-fde-tools", "tut-code-security"], []),
 "subagent": (["tut-code-context", "tut-code-plan-first"], []),
 "skill": (["tut-code-context", "tut-code-cost-effect"], []),
 "hook": (["tut-code-verify", "tut-code-security"], []),
 "prompt-injection": (["tut-code-security", "tut-fde-production"], []),
 "sandbox": (["tut-code-security", "tut-code-parallel"], []),
 "agents-md": (["tut-code-agents-md", "tut-code-context"], []),
 "plan-mode": (["tut-code-plan-first", "tut-code-first-project"], []),
 "worktree": (["tut-code-parallel"], []),
 "headless": (["tut-code-parallel"], []),
 "test": (["tut-code-verify", "tut-code-bug-report"], ["swe-bench"]),
 "localhost": (["tut-ship-local"], []),
 "commit": (["tut-ship-git", "tut-code-first-project"], []),
 "static-site": (["tut-ship-pages", "tut-ship-local"], []),
 "dns-https": (["tut-ship-domain"], []),
 "env-secret": (["tut-ship-secrets", "tut-code-security"], []),
 "negative-prompt": (["tut-video-one-shot", "tut-image-prompt-scene"], []),
 "reference-image": (["tut-image-consistent-set", "tut-video-consistent"], []),
 "mask": (["tut-image-edit-keep", "tut-image-cutout", "tut-image-text"], ["sam-segment-anything"]),
 "transparent-bg": (["tut-image-cutout"], []),
 "tts": (["tut-voice-tone"], []),
 "voice-clone": (["tut-voice-clone"], []),
 "evals": (["tut-fde-evals", "tut-fde-production"], []),
 "benchmark": (["tut-code-cost-effect"], ["mmlu", "swe-bench", "gpqa-graduate-level-google-proof-qa-benchmark"]),
 "pass-k": (["tut-fde-evals"], ["codex-evaluating-large-language-models-trained-on-code"]),
 "fde": (["tut-fde-what", "tut-fde-frontier", "tut-fde-scale"], []),
}
out = []
for t in T:
    les, pap = WHERE.get(t["k"], ([], []))
    out.append({**t, "lessons": les, "papers": pap})
missing = [t["k"] for t in T if t["k"] not in WHERE]
assert not missing, missing
doc = {"note": "概念小词典：由 tools/glossary/mk_glossary.py 生成，别直接改。定义是本站自己写的通用说法，数字留在对应的课和论文精读里。",
       "groups": GROUPS, "terms": out}
open("content/glossary.json", "w").write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print(len(out), "terms")

# 英文版：编号、分组、相关词、课和论文精读跟中文版一样，文字来自 terms_en.py
from terms_en import GROUPS_EN, E, LAB_EN
miss = [t["k"] for t in out if t["k"] not in E]
assert not miss, f"terms_en.py 缺这些词：{miss}"
en_terms = []
for t in out:
    term, short, text, plain, match = E[t["k"]]
    x = {**t, "term": term, "en": "", "short": short, "text": text, "plain": plain, "match": match}
    if t.get("lab"): x["lab"] = {**t["lab"], **LAB_EN[t["k"]]}
    en_terms.append(x)
en_groups = [{**g, "title": GROUPS_EN[g["k"]][0], "desc": GROUPS_EN[g["k"]][1]} for g in GROUPS]
doc_en = {"note": "Glossary (English). Generated by tools/glossary/mk_glossary.py from terms_en.py; don't edit by hand.", "groups": en_groups, "terms": en_terms}
open("content/glossary.en.json", "w").write(json.dumps(doc_en, ensure_ascii=False, indent=2) + "\n")
print(len(en_terms), "English terms")
