# tools：论文精读的生成与检查脚本

这些脚本是写论文精读时用的工作脚本，之前只存在临时工作区里，现在收进仓库。完整流程见 `docs/项目说明.md`。

## 目录
- `paper/`：每篇精读的生成脚本 `mk_<名字>.py`，以及共用的 `helpers.py`（P、LI、CO、FX、QZ、FIG 等内容块）。运行后写到 `content/articles/<slug>.json`。
- `plain/`：小白版配图脚本。`pic.py` 提供画图函数和配色，其余每个文件画一篇的配图，输出到 `site/assets/plain/`。`patch.py` 和 `b2.py`～`b6.py` 是给早期文章补小白版的补丁脚本，`outline.py <slug>` 打印一篇文章的结构。
- `check/`：
  - `chk.py`：检查链接和手机宽度下的溢出
  - `shot.py`：截图
  - `prev.py`：把 SVG 拼成网格预览
  - `sha.mjs`：计算来源网址的存档文件名

## 路径
所有脚本按自身位置找仓库根目录。要写到别处时，用环境变量 `LYRA_ROOT` 指定，例如：

```
LYRA_ROOT=/tmp/试跑 python3 tools/paper/mk_mixtral.py
```

## 注意
- `content/articles/*.json` 才是最终版本。下面 21 篇早期文章在生成后又被 `plain/` 里的补丁脚本修改过，直接重跑对应的 `mk_*.py` 会覆盖这些修改：Adam、Attention Is All You Need、Bahdanau 注意力、BERT、BPE、Chinchilla、DeepSeek-R1、DPO、GPT-1、GPT-2、GPT-3、InstructGPT、Layer Normalization、ResNet、RoPE、Scaling Laws、Seq2Seq、稀疏混合专家、Switch Transformer、T5、word2vec。要改这些文章，直接改 JSON，或者先试跑到临时目录，对比差异后再决定。
- 其余文章用对应脚本重跑，生成的结果与仓库中的文件逐字节相同（2026-12-04 核对过）。
