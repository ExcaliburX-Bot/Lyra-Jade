/* 封面主题物件：每篇在构建时挑一个，前端（site/assets/cover-art.js）按名字画出来。
   只看标题（中文标题；英文版沿用中文版的结果，两边封面一致），按下面的顺序找第一个对上的；
   都对不上时按栏目给默认物件，再对不上就按文章哈希在几个通用物件里轮换，免得一排封面都一样。
   自动判断不准时，在文章 JSON 里写 "cover_object": "chip" 覆盖。
   新增物件：在 OBJECTS 里加一行（越具体的越往前放），再到 cover-art.js 里画出来。 */
export const OBJECTS = [
  { k: "shield", zh: "盾牌", re: /安全|攻击|漏洞|隐私|风险|防守|防御|合规|补丁|security|attack|vulnerab|privacy|\brisks?\b|defen[cs]e|safety/i },
  { k: "wave",   zh: "声波", re: /语音|音频|音乐|音效|ASR|TTS|声音|对口型|接话|audio|voice|speech|music|sound/i },
  { k: "film",   zh: "影片", re: /视频|动画|短片|影像|电影|世界模型|Genie|video|animation|film|movie|world model/i },
  { k: "lens",   zh: "镜头", re: /图片|图像|看图|图文|视觉|多模态|SVG|照片|绘图|画图|OCR|image|vision|visual|photo|multimodal/i },
  { k: "flask",  zh: "烧瓶", re: /药|蛋白|分子|细胞|肿瘤|医疗|医学|生物|(?<!强)化学|质谱|聚变|等离子|天文|行星|科研|科学|drug|protein|molecul|\bcells?\b|cancer|tumou?r|medic|biolog|chemi|plasma|fusion|astro|planet|scien/i },
  { k: "robot",  zh: "机器人", re: /智能体|代理|Agent|机器人|具身|电脑操作|robot|embodied|operator/i },
  { k: "docs",   zh: "文档", re: /文档|报告|知识|wiki|文章|新闻|摘要|PDF|Docling|document|report|knowledge|news|article/i },
  { k: "chip",   zh: "芯片", re: /芯片|GPU|算力|显存|内存|硬件|主机|电脑|DGX|RTX|AMD|CPU|集群|5G|6G|chip|hardware|compute|cluster|desktop|laptop|memory/i },
  { k: "search", zh: "放大镜", re: /搜索|检索|查找|RAG|search|retriev|lookup/i },
  { k: "code",   zh: "代码窗口", re: /代码|编程|\bPR\b|bug|API|SDK|\bCLI\b|开发者|软件开发|\bRust\b|GitHub|Codex|Android|iOS|应用开发|\bcode\b|coding|developer|programm|SWE/i },
  { k: "coin",   zh: "硬币", re: /美元|美分|价格|降价|计费|成本|IPO|融资|募资|营收|英镑|price|pricing|\bcost|cheap|funding|revenue|billing/i },
  { k: "globe",  zh: "地球", re: /多语言|方言|翻译|多语|政府|国家|全球|北约|智利|英国|language|dialect|translat|multilingual|government|global|NATO|countr/i },
  { k: "bubble", zh: "对话气泡", re: /对话|聊天|ChatGPT|助手|问答|客服|chat|conversation|assistant/i },
  { k: "layers", zh: "层叠", re: /数据集|数据|基准|Bench|评测|跑分|测评|排行|dataset|\bdata\b|benchmark|\beval|leaderboard/i },
  { k: "gear",   zh: "齿轮", re: /工具|插件|自动化|工作流|技能|MCP|设置|tool|plugin|workflow|automat|skill|integrat/i },
  { k: "book",   zh: "书本", re: /学习|教程|课程|培训|上手|教育|learn|tutorial|course|guide|educat/i },
  { k: "bolt",   zh: "闪电", re: /更快|加速|速度|延迟|实时|吞吐|fps|speed|faster|latency|real-time|throughput/i },
  { k: "cloud",  zh: "云", re: /云|部署|上线|服务器|cloud|deploy|server|hosting/i },
  { k: "graph",  zh: "柱状图", re: /增长|提升|翻倍|下降|实测|规律|准确率|成功率|growth|improv|accuracy|study/i },
  { k: "nodes",  zh: "神经网络", re: /推理|训练|参数|神经|注意力|Transformer|记忆|reasoning|training|parameter|neural|attention/i },
  { k: "cube",   zh: "立方体", re: /开源|发布|开放|套件|open[- ]source|release|open weights|launch/i },
  { k: "orb",    zh: "星球", re: null }
];
const KEYS = new Set(OBJECTS.map(o => o.k));
const BY_CAT = { paper: "book", howto: "gear", biz: "coin", insight: "graph", deep: "nodes", research: "flask" };
const NEUTRAL = ["orb", "cube", "nodes"];

export function coverObject(a = {}) {
  if (a.cover_object && KEYS.has(a.cover_object)) return a.cover_object;
  const title = a.title || "";
  /* 论文精读的标题都以「精读《…》」开头，去掉这几个字再判断，免得都被当成“学习” */
  const hay = a.category === "paper" ? title.replace(/^精读/, "") : title;
  for (const o of OBJECTS) if (o.re && o.re.test(hay)) return o.k;
  if (BY_CAT[a.category]) return BY_CAT[a.category];
  let h = 0; for (const c of String(a.slug || title)) h = (h * 31 + c.codePointAt(0)) >>> 0;
  return NEUTRAL[h % NEUTRAL.length];
}

/* 同一篇的候选物件，按优先级排（手写的 → 标题对上的 → 栏目默认 → 通用轮换），给“同一天别撞图标”用 */
export function coverCandidates(a = {}) {
  const out = [];
  const add = k => { if (k && KEYS.has(k) && !out.includes(k)) out.push(k); };
  if (a.cover_object) add(a.cover_object);
  const title = a.title || "", hay = a.category === "paper" ? title.replace(/^精读/, "") : title;
  for (const o of OBJECTS) if (o.re && o.re.test(hay)) add(o.k);
  add(BY_CAT[a.category]);
  let h = 0; for (const c of String(a.slug || title)) h = (h * 31 + c.codePointAt(0)) >>> 0;
  for (let i = 0; i < NEUTRAL.length; i++) add(NEUTRAL[(h + i) % NEUTRAL.length]);
  return out;
}

/* 一组文章挑物件：同一天的卡片尽量不用同一个物件（一排三张都是声波时，第二、三张换成各自的下一个候选）。
   手写了 cover_object 的不改。返回 slug → 物件 */
export function coverObjectsByDay(list = []) {
  const used = new Map(), out = new Map();
  for (const a of list) {
    const day = a._day || a.date || "", seen = used.get(day) || new Set();
    const cands = coverCandidates(a);
    const pick = a.cover_object && KEYS.has(a.cover_object) ? a.cover_object : (cands.find(k => !seen.has(k)) || cands[0] || "orb");
    seen.add(pick); used.set(day, seen); out.set(a.slug, pick);
  }
  return out;
}

