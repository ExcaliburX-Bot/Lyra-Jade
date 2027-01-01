"""数一数教材里的“望明月”：给「大模型第 5、6 课」核对用。
用法：先跑一次 site/assets/lab/tiny_poet.py（会下载 tang.csv），再在同一个目录里跑 python3 tiny_poet_counts.py"""
import csv
poems = []
for row in csv.DictReader(open("tang.csv", encoding="utf-8")):
    lines = row["内容"].replace("。", "，").strip("，").split("，")
    if len(lines) % 4 == 0 and all(len(s) == 5 and all("\u4e00" <= c <= "\u9fff" for c in s) for s in lines): poems.append(lines)
every = [s for p in poems for s in p]
fourth = [s for s in every if s[3] == "明"]
print(f"教材和考题一共 {len(poems)} 首，{len(every)} 句")
print(f"第四个字是“明”的有 {len(fourth)} 句，第五个字是“月”的有 {sum(s[4] == '月' for s in fourth)} 句")
print(f"出现“望明月”的有 {sum('望明月' in s for s in every)} 句；“举头望”开头的有：{'、'.join(s for s in every if s.startswith('举头望'))}")
