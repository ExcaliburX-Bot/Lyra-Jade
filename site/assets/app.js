/* =========================================================
   1. 站点配置 —— 换品牌只改这里
   ========================================================= */
const SITE = { brand: "玲珑玉 Lyra-Jade", today: "2026-11-18", pageSize: 30 };

/* =========================================================
   2. 多语言文案
   ========================================================= */
const I18N = {
  zh:{sideCollapse:"收起侧栏",sideExpand:"展开侧栏",searchOrAsk:"搜索解读",loginSignup:"登录 / 免费注册",syncHint:"收藏、阅读进度跨设备同步",navJiedu:"AI 解读",changelog:"进化日志",
    themeSystem:"跟随系统",themeLight:"浅色",themeDark:"深色",themeNote:"",styleTitle:"风格",styleJade:"雅致",styleJadeNote:"宋体标题、玉色点缀，默认",styleVivid:"鲜明",styleVividNote:"彩色封面",styleCoss:"简约",styleCossNote:"黑白灰，适合长读",sysNow:"现在是{x}",
    login:"登录",member:"会员",subscribe:"订阅",search:"搜索",submit:"投稿",podFeed:"播客订阅源",
    eyebrow:"AI 信息侦查员 · 每日更新",h1a:"AI 精华，",h1b:"讲到你懂。",
    stats:"从官方原文读起，讲解每一条 AI 资讯。已解读 <b>{n}</b> 篇。",
    qPh:"搜标题或标签，比如「语音」「Agent」",all:"全部",byTime:"按时间",byLane:"按栏目",
    featured:"今日精选",readFull:"读全文",min:"{n} 分钟",verified:"已核对",
    countLine:"最新解读 · 共 <b>{n}</b> 篇，按发布时间排",countFiltered:"「{c}」· 共 <b>{n}</b> 篇",countSearch:"搜索「{q}」· 找到 <b>{n}</b> 篇",
    today:"今天",yesterday:"昨天",md:"{m} 月 {d} 日",dayMeta:"{md} · {w} · {n} 篇",headAbove:"，头条在上面",nAbove:"，其中 {n} 篇在上面",
    weeks:["星期日","星期一","星期二","星期三","星期四","星期五","星期六"],
    loadMore:"加载更多",noMore:"已经到底了",empty:"没有找到相关解读，换个关键词试试",
    lanePieces:"{n} 篇",seeAll:"看全部",archive:"全部 {n} 篇目录 · 按月份",ym:"{y} 年 {m} 月",
    pod:"播客",
    nPicks:"精选好文",pickEyebrow:"精选好文 · 原文配精读",pickH1a:"好文章，",pickH1b:"读透再收藏。",pickStats:"我们读到的特别好的文章，逐节讲清它说了什么、哪些要打折扣 · 已收 <b>{n}</b> 篇",pickCount:"已收 <b>{n}</b> 篇，最新的在前",
    nPapers:"论文精读",paperEyebrow:"论文精读 · 一篇讲透一篇",paperH1a:"把论文",paperH1b:"真正读懂。",paperStats:"有深度，也让普通人看得懂 · 已精读 <b>{n}</b> 篇",paperLatest:"最新一篇",paperAll:"按时间看全部 {n} 篇 ↓",paperCount:"已精读 <b>{n}</b> 篇，最新的在前",
    topicsLabel:"专题",topicEyebrow:"专题 · 按厂商看",topicH1b:"专题",topicStats:"{sub} · 共 <b>{n}</b> 篇解读，按发布时间排",countTopic:"「{c}」专题 · 共 <b>{n}</b> 篇",topicEmpty:"这个专题还没有解读，有新发布会第一时间补上。",
    grpDaily:"每天更新",grpTools:"工具",grpLearn:"关于",grpCoop:"开发者",nRss:"RSS 订阅",nHow:"AI 生成说明",nApi:"内容 API",
    nToday:"今天",nMember:"会员计划",nBrief:"我的日报",nWeekly:"周报",nTopics:"专题",nPodcast:"播客",nIdeas:"灵感引擎",nLearn:"边做边学",nCourses:"在线课程",nPrices:"模型价格",nStudio:"我们出品",nAbout:"关于我们",tagMember:"会员",tagNew:"新",
    subTitle:"别靠刷到。",subText:"用 RSS 订阅，新解读一发布就送到你的阅读器。",subBtn:"RSS 订阅",
    footTag:"每天替你读完全球 AI，再陪你把它用起来。",footMotto:"保持好奇，继续创造",
    signupFree:"注册（免费）",google:"用 Google 账号登录",orEmail:"或用邮箱",emailPh:"你的邮箱",pwdPh:"密码",magic:"邮箱收登录链接",noAccount:"没有账号？免费注册 →",redeem:"有激活码？直接兑换会员 →",signup:"注册",
    demo:"演示版：还没接入后端",todo:"演示版：这个栏目还没搭建",
    searchPh:"搜索标题、厂商或栏目…",kNav:"选择",kOpen:"打开",kClose:"关闭",sArticles:"解读",sLearn:"学习方向",sTerms:"概念小词典",sTerm:"概念",sLessons:"课程",sAsk:"问 AI 助手",
    askStub:"接入 AI 后，这里会基于站内全部解读直接回答「{q}」，并附上引用的文章。",recent:"最近更新",
    back:"返回 AI 解读",srcTitle:"已核对来源",related:"继续读",
    bodyH1:"发生了什么",bodyH2:"为什么值得关注",bodyH3:"怎么用起来",
    bodyP:"（示例正文）这里是文章正文的占位内容。接入 CMS 或 Markdown 文件后，会显示完整的解读：先用一两段讲清楚事情本身，再拆开关键数字和对比，最后给出普通人能直接上手的做法。",
    srcItems:["官方公告 / 发布博客","论文或技术报告原文","独立评测与第三方数据"]},
  en:{sideCollapse:"Collapse sidebar",sideExpand:"Expand sidebar",searchOrAsk:"Search explainers",loginSignup:"Log in / Sign up free",syncHint:"Sync bookmarks and progress across devices",navJiedu:"AI Explained",changelog:"Changelog",
    themeSystem:"System",themeLight:"Light",themeDark:"Dark",themeNote:"",styleTitle:"Style",styleJade:"Refined",styleJadeNote:"Serif headings, jade accents, default",styleVivid:"Vivid",styleVividNote:"Color covers",styleCoss:"Minimal",styleCossNote:"Black and white, easy on long reads",sysNow:"Currently {x}",
    login:"Log in",member:"Membership",subscribe:"Subscribe",search:"Search",submit:"Submit",podFeed:"Podcast feed",
    eyebrow:"Your AI scout · Updated daily",h1a:"The best of AI, ",h1b:"made clear.",
    stats:"Straight from the original source, every AI story explained. <b>{n}</b> explainers so far.",
    qPh:"Search titles or tags, e.g. \"voice\", \"agent\"",all:"All",byTime:"By date",byLane:"By section",
    featured:"Today's pick",readFull:"Read",min:"{n} min",verified:"Checked",
    countLine:"Latest · <b>{n}</b> explainers, newest first",countFiltered:"\"{c}\" · <b>{n}</b> explainers",countSearch:"\"{q}\" · <b>{n}</b> results",
    today:"Today",yesterday:"Yesterday",md:"{mon} {d}",dayMeta:"{md} · {w} · {n}",headAbove:", top story above",nAbove:", {n} of them above",
    weeks:["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],
    loadMore:"Load more",noMore:"That's everything",empty:"Nothing found. Try another keyword.",
    lanePieces:"{n}",seeAll:"See all",archive:"All {n} explainers · by month",ym:"{mon} {y}",
    pod:"Podcast",
    nPicks:"Editor's picks",pickEyebrow:"Editor's picks",pickH1a:"Great writing, ",pickH1b:"read closely.",pickStats:"<b>{n}</b> picks so far",pickCount:"<b>{n}</b> picks, newest first",
    nPapers:"Paper deep dives",paperEyebrow:"Paper deep dives · one paper at a time",paperH1a:"Papers, ",paperH1b:"truly understood.",paperStats:"In depth, in plain language · <b>{n}</b> explained so far",paperLatest:"Latest",paperAll:"Browse all {n} by date ↓",paperCount:"<b>{n}</b> explained, newest first",
    topicsLabel:"Topics",topicEyebrow:"Topic · by company",topicH1b:"explained",topicStats:"{sub} · <b>{n}</b> explainers, newest first",countTopic:"{c} · <b>{n}</b> explainers",topicEmpty:"No explainers on this topic yet. We'll cover the next release as soon as it lands.",
    grpDaily:"Daily",grpTools:"Tools",grpLearn:"About",grpCoop:"Developers",nRss:"RSS feed",nHow:"How we use AI",nApi:"Content API",
    nToday:"Today",nMember:"Membership",nBrief:"My brief",nWeekly:"Weekly",nTopics:"Topics",nPodcast:"Podcast",nIdeas:"Idea library",nLearn:"Learn by doing",nCourses:"Online courses",nPrices:"Model prices",nStudio:"Our projects",nAbout:"About us",tagMember:"Pro",tagNew:"New",
    subTitle:"Don't leave it to the feed.",subText:"Subscribe with RSS and new explainers land in your reader as soon as they're published.",subBtn:"RSS feed",
    footTag:"We read the world's AI news every day, then help you put it to work.",footMotto:"Stay curious, keep creating",
    signupFree:"Sign up (free)",google:"Continue with Google",orEmail:"or use email",emailPh:"Your email",pwdPh:"Password",magic:"Email me a login link",noAccount:"No account? Sign up free →",redeem:"Have a code? Redeem membership →",signup:"Sign up",
    demo:"Demo: backend not connected yet",todo:"Demo: this section isn't built yet",
    searchPh:"Search titles, companies or sections…",kNav:"navigate",kOpen:"open",kClose:"close",sArticles:"Explainers",sLearn:"Learning paths",sTerms:"Glossary",sTerm:"Term",sLessons:"Lessons",sAsk:"Ask AI",
    askStub:"",recent:"Recently published",
    back:"Back to AI Explained",srcTitle:"Sources checked",related:"Keep reading",
    bodyH1:"What happened",bodyH2:"Why it matters",bodyH3:"How to use it",
    bodyP:"",
    srcItems:["Official announcement / blog","Original paper or tech report","Independent benchmarks and third-party data"]},
  ja:{nPicks:"厳選記事",sideCollapse:"サイドバーを折りたたむ",sideExpand:"サイドバーを広げる",searchOrAsk:"検索、または AI に質問",loginSignup:"ログイン / 無料登録",syncHint:"ブックマークと進捗をデバイス間で同期",navJiedu:"AI 解説",changelog:"更新履歴",
    themeSystem:"システムに従う",themeLight:"ライト",themeDark:"ダーク",themeNote:"記事ページでは右下の Aa から読書テーマを変更できます",sysNow:"現在：{x}",
    login:"ログイン",member:"メンバー",subscribe:"購読",search:"検索",submit:"投稿",podFeed:"ポッドキャスト配信",
    eyebrow:"AI 情報スカウト · 毎日更新",h1a:"AI のエッセンスを、",h1b:"わかるまで。",
    stats:"出典確認済み · 中英日で同時更新 · 解説 <b>{a}</b> 本、実践 <b>{b}</b> 本",
    qPh:"タイトルやタグで検索（例：音声、Agent）",all:"すべて",byTime:"新着順",byLane:"カテゴリ別",
    featured:"今日のピックアップ",readFull:"全文を読む",min:"{n} 分",verified:"確認済み",
    countLine:"最新の解説 · 全 <b>{n}</b> 本",countFiltered:"「{c}」· <b>{n}</b> 本",countSearch:"「{q}」· <b>{n}</b> 件",
    today:"今日",yesterday:"昨日",md:"{m} 月 {d} 日",dayMeta:"{md} · {w} · {n} 本",headAbove:"、トップは上に",nAbove:"、うち {n} 本は上に",
    weeks:["日曜日","月曜日","火曜日","水曜日","木曜日","金曜日","土曜日"],
    loadMore:"もっと見る",noMore:"これで全部です",empty:"見つかりませんでした。別のキーワードでお試しください",
    lanePieces:"{n} 本",seeAll:"すべて見る",archive:"全 {n} 本の目次 · 月別",ym:"{y} 年 {m} 月",
    pod:"ポッドキャスト",
    grpDaily:"毎日更新",grpTools:"ツール",grpLearn:"学ぶ・作る",grpCoop:"お問い合わせ",
    nToday:"今日",nMember:"メンバープラン",nBrief:"マイ日報",nWeekly:"週報",nTopics:"特集",nPodcast:"ポッドキャスト",nIdeas:"アイデア集",nLearn:"やりながら学ぶ",nCourses:"オンライン講座",nPrices:"モデル価格",nStudio:"制作物",nAbout:"私たちについて",tagMember:"会員",tagNew:"新",
    subTitle:"流し見に頼らない。",subText:"毎晩届く解説日報で、その日の新着をまとめてチェック。",subBtn:"無料で購読",
    footTag:"世界の AI を毎日読み、使えるところまで伴走します。",footMotto:"好奇心を持ち、創り続けよう",
    signupFree:"登録（無料）",google:"Google でログイン",orEmail:"またはメールで",emailPh:"メールアドレス",pwdPh:"パスワード",magic:"ログインリンクをメールで受け取る",noAccount:"アカウントがない？無料登録 →",redeem:"コードをお持ちの方 →",signup:"登録",
    demo:"デモ版：バックエンド未接続",todo:"デモ版：このページは準備中です",
    searchPh:"記事を検索、または質問…",kNav:"選択",kOpen:"開く",kClose:"閉じる",sArticles:"解説",sAsk:"AI に質問",
    askStub:"AI を接続すると、サイト内の全記事をもとに「{q}」に回答し、引用記事も表示します。",recent:"最近の更新",
    back:"AI 解説に戻る",srcTitle:"確認済みの出典",related:"続けて読む",
    bodyH1:"何が起きたか",bodyH2:"なぜ注目すべきか",bodyH3:"どう使うか",
    bodyP:"（サンプル本文）ここは本文のプレースホルダーです。CMS や Markdown を接続すると全文が表示されます。",
    srcItems:["公式発表 / ブログ","論文・技術レポート原文","第三者ベンチマーク"]}
};
const MON_EN=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];

/* 栏目定义：key、三语名称、封面主色相 */
const CATS = [
  {k:"product", zh:"产品发布", en:"Launches", ja:"新製品", hue:158},
  {k:"research",zh:"研究解读", en:"Research", ja:"研究解説", hue:220},
  {k:"deep",    zh:"深度",     en:"Deep dives",ja:"深掘り", hue:30},
  {k:"biz",     zh:"商业动态", en:"Business", ja:"ビジネス", hue:300},
  {k:"howto",   zh:"AI 实操",  en:"How-to",   ja:"AI 実践", hue:265},
  {k:"visual",  zh:"商业视觉实战",en:"Visual work",ja:"ビジュアル実践",hue:15},
  {k:"insight", zh:"洞察",     en:"Insights", ja:"インサイト",hue:190},
  {k:"paper",   zh:"论文精读", en:"Paper deep dives", ja:"論文精読", hue:48},
  {k:"tutorial",zh:"教程",     en:"Tutorials", ja:"チュートリアル", hue:340},
  {k:"pick",    zh:"精选好文", en:"Editor's picks", ja:"厳選記事", hue:160},
  {k:"other",   zh:"其他",     en:"Other",    ja:"その他", hue:95}
];
const HANDS_ON = new Set(["howto","visual"]); // 计入「实操库」的栏目

/* 侧栏 / 页脚导航：只放已经做好的页面；会员、日报、播客等做好后再加回来 */
const NAV = [
  {g:"grpDaily"},{t:"navJiedu",i:"book",on:true},{t:"nPapers",i:"cap",href:"papers.html",sec:"paper"},{t:"nLearn",i:"route",href:"learn.html",sec:"learn"},{t:"nCourses",i:"layers",href:"courses.html",sec:"courses",zhOnly:true},{t:"nPicks",i:"star",href:"picks.html",sec:"pick",zhOnly:true},{t:"nWeekly",i:"cal",href:"weekly.html",sec:"weekly",zhOnly:true},{t:"nIdeas",i:"bulb",href:"ideas.html",sec:"ideas",zhOnly:true},{t:"nRss",i:"rss",href:"rss.xml"},
  {g:"grpTools"},{t:"nPrices",i:"grid",href:"prices.html",sec:"prices"},
  {g:"grpLearn"},{t:"nAbout",ava:true,href:"about.html"},{t:"nHow",i:"info",href:"about.html#ai"},
  {g:"grpCoop"},{t:"nApi",i:"code",href:"api/v1/articles.json",root:true}
];
const FOOT = { fDaily:[["navJiedu"],["nPapers","papers.html"],["nLearn","learn.html"],["nCourses","courses.html"],["nPicks","picks.html"],["nWeekly","weekly.html"],["nIdeas","ideas.html"],["nRss","rss.xml"]], fLearn:[["nAbout","about.html"],["nHow","about.html#ai"]], fCoop:[["nPrices","prices.html"],["nApi","api/v1/articles.json",true]] };

/* =========================================================
   3. 数据：由 build.mjs 注入 window.SITE_DATA
   ========================================================= */
const DATA = window.SITE_DATA || {articles:[], today:new Date().toISOString().slice(0,10)};
const BASE = window.SITE_BASE || "./";            /* 到网站根目录：资源、API */
const HOME = window.SITE_HOME || BASE;             /* 到本语言首页所在目录：首页、文章、关于、RSS */
/* 「今天」「昨天」按读者打开页面时的北京时间算，不按构建时间：几天没重新构建，日期标题也不会过时 */
SITE.today = (()=>{ try{ return new Date().toLocaleDateString("sv-SE",{timeZone:"Asia/Shanghai"}); }catch(e){ return DATA.today || SITE.today; } })();
const ARTICLES = DATA.articles || [];
const TOPICS = DATA.topics || [];                    /* 专题（Claude、OpenAI、Gemini、Grok……），见 scripts/lib/topics.mjs */
const TOPIC = TOPICS.find(t=>t.k===DATA.topic) || null; /* 在专题页上：只看这个专题 */
/* 专题标志：有官方标志的用标志（符号表在 logos.js），没有的用首字 */
const topicLogo=(x,cls="lg")=>x.logo?`<svg class="${cls}" aria-hidden="true" focusable="false"><use href="#lg-${x.k}"/></svg>`:"";
const tpMark=x=>x.logo?`<span class="tp-mark tp-logo">${topicLogo(x)}</span>`:`<span class="tp-mark">${esc(x.name.slice(0,1))}</span>`;
const SECTION = DATA.section || null;                /* 在论文精读页上：只看论文精读 */
const NEWS = ARTICLES.filter(a=>a.cat!=="paper"&&a.cat!=="tutorial"&&a.cat!=="pick");    /* 论文精读只在论文精读页出现，首页（AI 解读）和专题页都不放 */
const POOL = TOPIC ? NEWS.filter(a=>(a.tp||[]).includes(TOPIC.k)) : SECTION ? ARTICLES.filter(a=>a.cat===SECTION) : NEWS;
const FEATURED = TOPIC || SECTION ? null : (NEWS.find(a=>a.slug===DATA.featured) || NEWS[0] || null);
const LIST = !!document.getElementById("feed");          // 列表页才有
const artUrl = a => `${HOME}a/${a.slug}.html`;

/* =========================================================
   4. 状态与工具
   ========================================================= */
const S = { lang:window.SITE_LANG==="en"?"en":"zh", cat:"all", view:"time", q:"", shown:SITE.pageSize, theme:document.documentElement.dataset.themeDefault||"dark", style:"jade" };
try{ const P=JSON.parse(localStorage.getItem("wg-prefs")||"{}"); Object.assign(S, P); if(P.sv!==2) S.style=P.style==="coss"?"coss":"jade"; S.q=""; S.shown=SITE.pageSize; S.cat="all"; }catch(e){}
S.lang=window.SITE_LANG==="en"?"en":"zh"; // 语言跟着页面走：中文在根目录，英文在 en/ 下
const save=()=>{try{localStorage.setItem("wg-prefs",JSON.stringify({lang:S.lang,view:S.view,theme:S.theme,style:S.style,side:S.side,sv:2}))}catch(e){}};
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const t=(k,v={})=>{let s=(I18N[S.lang][k]??I18N.zh[k]??k);if(typeof s==="string")for(const x in v)s=s.replaceAll(`{${x}}`,v[x]);return s};
const catName=k=>{const c=CATS.find(c=>c.k===k);return c?c[S.lang]:k};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const icon=n=>`<svg class="i"><use href="#i-${n}"/></svg>`;
function toast(msg){const el=$("#toast");el.textContent=msg;el.classList.add("show");clearTimeout(toast.t);toast.t=setTimeout(()=>el.classList.remove("show"),2200)}

function mdLabel(iso){const[y,m,d]=iso.split("-").map(Number);return S.lang==="en"?t("md",{mon:MON_EN[m-1],d}):t("md",{m,d})}
function short(iso){return iso.slice(5)}
function fmtDate(d){return d.toISOString().slice(0,10)}

/* 封面配图（雅致风格）：等高线纹理 + 主题物件，画法在 assets/cover-art.js，物件种类在构建时定好（a.ob） */
function strHash(s){let h=2166136261;for(const c of String(s))h=Math.imul(h^c.codePointAt(0),16777619)>>>0;return h}
function coverArt(a){
  if(!window.CoverArt)return{tx:"",ob:""};
  return{tx:CoverArt.tex(strHash(a.id||a.title)),ob:`<div class="cv-obj">${CoverArt.obj(a.ob||"orb")}</div>`};
}
/* 生成式封面：根据文章随机生成配色和版式，替换成真实图片时改这里 */
function cover(a){
  if(a.cv){ /* 按内容生成的封面：版式、配图在构建时定好，这里只上色 */
    const {html,layout,hue,light}=a.cv, art=coverArt(a);
    const bg=light?`linear-gradient(160deg,hsl(${hue} 45% 97%),hsl(${hue} 32% 90%))`:`linear-gradient(150deg,hsl(${hue} 38% 14%),hsl(${(hue+28)%360} 42% 7%))`;
    const acc=light?`hsl(${hue} 70% 38%)`:`hsl(${hue} 85% 68%)`;
    const glow=`hsl(${hue} 80% ${light?82:38}% / .5)`;
    return `<div class="cover cv cv-${layout}${light?" light":""}" data-g="${(a.h||0)%6}" style="--cbg:${bg};--cacc:${acc};--cglow:${glow}">${art.tx}${html}${art.ob}</div>`;
  }
  const c=CATS.find(c=>c.k===a.cat)||CATS[0], hue=(c.hue+a.h%40-20+360)%360;
  const light=a.v===3;
  const bg=light?`linear-gradient(160deg,hsl(${hue} 40% 96%),hsl(${hue} 30% 90%))`:`linear-gradient(150deg,hsl(${hue} 35% 13%),hsl(${(hue+30)%360} 40% 7%))`;
  const acc=light?`hsl(${hue} 65% 42%)`:`hsl(${hue} 85% 68%)`;
  const glow=`hsl(${hue} 80% ${light?80:35}% / .55)`;
  const head=a.title.split(/[：:]/)[0];
  const tail=(a.title.split(/[：:]/)[1]||"").split(/[，,]/)[0];
  const num=(a.title.match(/[\d.]+\s*(倍|%|万|亿|秒|B)?/)||[""])[0];
  let deco="";
  if(a.v===0&&num) deco=`<div class="cbig">${esc(num)}</div>`;
  else if(a.v===1) deco=`<div class="bars"><i style="width:${60+a.h%35}%"></i><i style="width:${35+a.h%30}%"></i><i style="width:${15+a.h%20}%"></i></div>`;
  else if(a.v===2){let w="";for(let i=0;i<34;i++)w+=`<i style="height:${15+Math.abs(Math.sin(i*0.7+a.h))*85}%"></i>`;deco=`<div class="wave">${w}</div>`}
  else deco=`<div class="ring"></div>`;
  return `<div class="cover${light?" light":""}" data-g="${(a.h||0)%6}" style="--cbg:${bg};--cacc:${acc};--cglow:${glow}">
    <div><div class="ck">${esc(a.co)} · ${esc(catName(a.cat))}</div></div>
    <div><div class="ch">${esc(head.length>22?head.slice(0,22)+"…":head)}${tail?`<br><b>${esc(tail.slice(0,16))}</b>`:""}</div>${deco}</div>
  </div>`;
}

/* 精选好文的卡片：一张剪下来贴在墙上的纸片。大引号 + 原文标题 + 作者，底下一条“成色条”：各种结论章各盖了几次 */
const PK_ST=[["solid","站得住","Holds up"],["tool","拿去就用","Use it"],["mixed","一半一半","Half right"],["discount","要打折扣","Take with salt"]];
function pickCard(a){
  const st=a.pk.st||{}, tot=PK_ST.reduce((s,[k])=>s+(st[k]||0),0), en=S.lang==="en";
  const meter=tot?`<div class="pk-meter" aria-label="${en?"Section verdicts":"各节结论"}">${PK_ST.map(([k])=>st[k]?`<i class="st-${k}" style="flex:${st[k]}"></i>`:"").join("")}</div>
    <div class="pk-legend">${PK_ST.filter(([k])=>st[k]).map(([k,zh,e])=>`<span class="st-${k}">${en?e:zh} ${st[k]}</span>`).join("")}</div>`:"";
  return `<article class="card pk-card" style="--tilt:${((a.h||0)%5)-2}deg" data-id="${a.id}" data-href="${artUrl(a)}" tabindex="0">
    <div class="pk-paper"><i class="pk-tape" aria-hidden="true"></i><span class="pk-q" aria-hidden="true">“</span>
      <div class="pk-orig">${esc(a.pk.o)}</div>
      <div class="pk-by">— ${esc(a.pk.by)}${a.pk.v?` · ${esc(a.pk.v)}`:""}</div>
      <p class="pk-sum">${esc(a.summary||"")}</p>${meter}
    </div>
    <div class="meta"><span>${en?"One cup of tea":"一盏茶"} · ${t("min",{n:a.min})}</span><i></i><time datetime="${a.date}">${short(a.date)}</time></div>
    <h3>${esc(a.title)}</h3>
  </article>`;
}

function card(a){
  if(a.cat==="pick"&&a.pk) return pickCard(a);
  return `<article class="card" data-id="${a.id}" data-href="${artUrl(a)}" tabindex="0">
    ${cover(a)}
    <div class="meta"><span>${t("min",{n:a.min})}</span><i></i><time datetime="${a.date}">${short(a.date)}</time></div>
    <h3>${esc(a.title)}</h3>
    ${a.pod?`<span class="pod">${icon("play")}${t("pod")} · ${a.pod}</span>`:""}
  </article>`;
}

/* =========================================================
   5. 渲染
   ========================================================= */
function filtered(){
  const q=S.q.trim().toLowerCase();
  return POOL.filter(a=>(S.cat==="all"||a.cat===S.cat)&&(!q||a.title.toLowerCase().includes(q)||catName(a.cat).toLowerCase().includes(q)||a.co.toLowerCase().includes(q)));
}

function renderStatic(){
  document.documentElement.lang={zh:"zh-CN",en:"en",ja:"ja"}[S.lang];
  $$("[data-t]").forEach(el=>el.textContent=t(el.dataset.t));
  if(SECTION==="paper"||SECTION==="pick"){const c=$(".crumb b");if(c)c.textContent=t(SECTION==="pick"?"nPicks":"nPapers")}   /* 论文精读页和论文文章页：顶栏写“论文精读”，不写“AI 解读” */
  if(SECTION==="ideas"){const c=$(".crumb b");if(c)c.textContent=t("nIdeas")}   /* 灵感引擎页：顶栏写“灵感引擎” */
  if(SECTION==="learn"){const c=$(".crumb b");if(c)c.textContent=t("nLearn")}
  if(SECTION==="courses"){const c=$(".crumb b");if(c)c.textContent=t("nCourses")}
  if(SECTION==="weekly"){const c=$(".crumb b");if(c)c.textContent=t("nWeekly")}
  if(SECTION==="prices"){const c=$(".crumb b");if(c)c.textContent=t("nPrices")}   /* 模型价格速查页 */
  $$("[data-ph]").forEach(el=>el.placeholder=t(el.dataset.ph));
  if(LIST)$("#q").placeholder=t("qPh");
  $$(".lang button").forEach(b=>b.classList.toggle("on",b.dataset.lang===S.lang));
  if(LIST)$("#heroStats").innerHTML=TOPIC?t("topicStats",{sub:esc(TOPIC.sub),n:POOL.length}):t("stats",{n:NEWS.length});
  if(LIST&&SECTION==="pick"&&!$(".pk-seal")){
    $(".hero")?.insertAdjacentHTML("afterbegin",`<span class="pk-seal" aria-hidden="true">${S.lang==="en"?"Editor's<br>pick":"编辑部<br>精选"}</span>`);
    $("#heroStats")?.insertAdjacentHTML("afterend",`<button class="pk-dice" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="4"/><circle cx="8.5" cy="8.5" r="1.4"/><circle cx="15.5" cy="15.5" r="1.4"/><circle cx="12" cy="12" r="1.4"/></svg>${S.lang==="en"?"Surprise me":"随手翻一篇"}</button>`);
    $(".pk-dice")?.addEventListener("click",e=>{const b=e.currentTarget,p=POOL[Math.floor(Math.random()*POOL.length)];if(!p)return;b.classList.add("roll");setTimeout(()=>location.href=artUrl(p),matchMedia("(prefers-reduced-motion:reduce)").matches?0:420)});
  }
  if(LIST&&SECTION){const k=SECTION==="pick"?"pick":"paper";$("[data-t=eyebrow]").textContent=t(k+"Eyebrow");$("[data-t=h1a]").textContent=t(k+"H1a");$("[data-t=h1b]").textContent=t(k+"H1b");$("#heroStats").innerHTML=t(k+"Stats",{n:POOL.length})}
  if(LIST&&TOPIC){$("[data-t=eyebrow]").textContent=t("topicEyebrow");$("[data-t=h1a]").innerHTML=topicLogo(TOPIC,"lg h1-lg")+esc(TOPIC.name)+" ";$("[data-t=h1b]").textContent=t("topicH1b")}
  // 专题条：链接到各专题页（专题页有自己的网址，方便分享和收藏）
  if(LIST&&SECTION){$("#topicBar")?.remove();$(".listing").classList.add("section-"+SECTION)}
  if(LIST&&!SECTION)$("#topicBar").innerHTML=`<span class="topics-h">${t("topicsLabel")}</span><div class="chips">`+
    `<a class="chip" href="${HOME}index.html" aria-pressed="${!TOPIC}">${t("all")}</a>`+
    TOPICS.filter(x=>x.n>0||TOPIC?.k===x.k).map(x=>`<a class="chip" href="${HOME}t/${x.k}.html" aria-pressed="${TOPIC?.k===x.k}">${topicLogo(x,"lg chip-lg")}${esc(x.name)}<span>${x.n}</span></a>`).join("")+`</div>`;
  // 侧栏
  $("#sideNav").innerHTML=NAV.filter(n=>!n.zhOnly||S.lang==="zh").map(n=>n.g?`<div class="side-group">${t(n.g)}</div>`:
    `<a href="${n.href?(n.root?BASE:HOME)+n.href:HOME+"index.html"}" class="${(n.on&&LIST&&!TOPIC&&!SECTION)||(n.sec&&n.sec===SECTION)?"on":""}" ${n.href?"":"data-home"}>${n.ava?`<img class="ava ava-img" src="${BASE}assets/brand/lyra-jade-emblem-160.webp" alt="">`:icon(n.i)}<span>${t(n.t)}</span></a>`+
    (n.t==="nRss"&&TOPICS.length?`<div class="side-group">${t("topicsLabel")}</div>`+TOPICS.filter(x=>x.n>0||TOPIC?.k===x.k).map(x=>`<a href="${HOME}t/${x.k}.html" class="side-tp ${TOPIC?.k===x.k?"on":""}">${tpMark(x)}<span>${esc(x.name)}</span><small>${x.n||""}</small></a>`).join(""):"")).join("")+
    `<div class="sub-card"><strong>${t("subTitle")}</strong><p>${t("subText")}</p><a class="btn btn-light btn-block" href="${HOME}rss.xml">${t("subBtn")}</a></div>`;
  // 页脚
  const li=arr=>arr.filter(([k])=>(k!=="nIdeas"&&k!=="nLearn"&&k!=="nCourses"&&k!=="nWeekly"&&k!=="nPicks")||S.lang==="zh").map(([k,h,root])=>`<li><a href="${h?(root?BASE:HOME)+h:HOME+"index.html"}" ${h?"":"data-home"}>${t(k)}</a></li>`).join("");
  for(const id in FOOT) $("#"+id).innerHTML=li(FOOT[id]);
  // 栏目筛选
  const cnt=k=>POOL.filter(a=>a.cat===k).length;
  if(LIST)$("#chips").innerHTML=`<button class="chip" data-cat="all" aria-pressed="${S.cat==="all"}">${t("all")}</button>`+
    CATS.filter(c=>cnt(c.k)>0).map(c=>`<button class="chip" data-cat="${c.k}" aria-pressed="${S.cat===c.k}">${c[S.lang]}<span>${cnt(c.k)}</span></button>`).join("");
  if(LIST){const one=CATS.filter(c=>cnt(c.k)>0).length<2;$(".filters")?.classList.toggle("is-hidden",one);if(one){S.cat="all";S.view="time"}}   /* 只有一个栏目时，“全部 / 某栏目”和“按栏目”都没有意义 */
  $$(".seg button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.view===S.view));
  // 主题菜单
  $$("#themeMenu [data-theme]").forEach(b=>b.classList.toggle("on",b.dataset.theme===S.theme));
  $$("#themeMenu [data-style]").forEach(b=>b.classList.toggle("on",b.dataset.style===S.style));
  $("#sysNow").textContent=t("sysNow",{x:matchMedia("(prefers-color-scheme: dark)").matches?t("themeDark"):t("themeLight")});
}

/* 首屏拼格：左边一大格是今日精选，右边两小格是紧跟着的两条头条（这两条不再在下面的时间流里重复出现） */
let SIDE_IDS=new Set();
function renderFeatured(){
  /* 论文精读页：最上面只放最新一篇，下面直接接学习路线；按时间看全部在页面最底下 */
  const paper=SECTION==="paper",F=paper?POOL[0]:FEATURED;
  const show=!!F&&S.cat==="all"&&!S.q;
  const side=show&&!paper?POOL.filter(a=>a.id!==F.id).slice(0,2):[];
  SIDE_IDS=new Set(side.map(a=>a.id));
  $("#featBox").innerHTML=show?`<div class="label">${paper?`<span>${t("paperLatest")}</span><a href="#archive" data-open-archive>${t("paperAll",{n:POOL.length})}</a>`:t("featured")}</div>
  <div class="bento${side.length?"":" bento-solo"}">
  <section class="feat">
    <a class="feat-cover" href="${artUrl(F)}" tabindex="-1">${cover(F)}</a>
    <div class="feat-body">
      <div class="tags"><span class="tag">${catName(F.cat)}</span>${F.verified?`<span class="verified">${icon("check")}${t("verified")}</span>`:""}<span class="mono muted">№ ${F.no??""} · ${esc(F.co)}</span></div>
      <h2><a href="${artUrl(F)}">${esc(F.title)}</a></h2>
      <p>${esc(F.summary)}</p>
      <div class="row"><a class="btn btn-light" href="${artUrl(F)}">${t("readFull")}</a><span>${short(F.date)} · ${t("min",{n:F.min})}</span></div>
    </div>
  </section>
  ${side.map(card).join("")}
  </div>`:"";
}

function renderTime(list){
  const head = S.q?t("countSearch",{q:esc(S.q),n:list.length}):S.cat!=="all"?t("countFiltered",{c:catName(S.cat),n:list.length}):TOPIC?t("countTopic",{c:esc(TOPIC.name),n:list.length}):SECTION?t(SECTION==="pick"?"pickCount":"paperCount",{n:list.length}):t("countLine",{n:list.length});
  if(!list.length) return `<p class="count-line">${head}</p><div class="empty">${TOPIC&&!S.q&&S.cat==="all"?t("topicEmpty"):t("empty")}</div>`;
  const vis=list.slice(0,S.shown).filter(a=>!(FEATURED&&S.cat==="all"&&!S.q&&(a.id===FEATURED.id||SIDE_IDS.has(a.id))));
  const groups=[];vis.forEach(a=>{const g=groups.at(-1);g&&g.date===a.date?g.items.push(a):groups.push({date:a.date,items:[a]})});
  const total=d=>list.filter(a=>a.date===d).length;
  const td=new Date(SITE.today+"T12:00:00Z"); const yd=new Date(td); yd.setUTCDate(yd.getUTCDate()-1);
  let html=`<p class="count-line">${head}</p>`;
  for(const g of groups){
    const dd=new Date(g.date+"T12:00:00Z");
    const name=g.date===SITE.today?t("today"):g.date===fmtDate(yd)?t("yesterday"):mdLabel(g.date);
    /* 这一天放在首屏拼格里的篇数（今日精选和右边两小格）：总数照算，但要说明有几篇在上面，免得和下面看到的篇数对不上 */
    const top=FEATURED&&S.cat==="all"&&!S.q?list.filter(a=>a.date===g.date&&(a.id===FEATURED.id||SIDE_IDS.has(a.id))):[];
    const above=top.length===1&&top[0].id===FEATURED.id?t("headAbove"):top.length?t("nAbove",{n:top.length}):"";
    html+=`<section class="day"><h2 class="day-h"><strong>${name}</strong><small>${t("dayMeta",{md:short(g.date),w:t("weeks")[dd.getUTCDay()],n:total(g.date)})}${above}</small></h2>
      <div class="grid">${g.items.map(card).join("")}</div></section>`;
  }
  html+=`<div class="more">${S.shown<list.length?`<button class="btn btn-ghost" id="loadMore">${t("loadMore")}</button>`:`<span class="muted">${t("noMore")}</span>`}</div>`;
  return html;
}

function renderLanes(list){
  if(!list.length) return `<div class="empty">${t("empty")}</div>`;
  const cats=S.cat==="all"?CATS:CATS.filter(c=>c.k===S.cat);
  return cats.map(c=>{
    const items=list.filter(a=>a.cat===c.k); if(!items.length) return "";
    return `<section class="lane"><div class="lane-h"><strong>${c[S.lang]}</strong><small>${t("lanePieces",{n:items.length})}</small><span class="sp"></span>
      <button class="round" data-scroll="-1" aria-label="上一组">${icon("chev-l")}</button><button class="round" data-scroll="1" aria-label="下一组">${icon("chev-r")}</button>
      <a href="#" class="all" data-cat-all="${c.k}">${t("seeAll")}</a></div>
      <div class="track">${items.slice(0,16).map(card).join("")}</div></section>`;
  }).join("");
}

function renderArchive(){
  $("#archTitle").textContent=t("archive",{n:POOL.length});
  if(!$("#archive").open){$("#archBody").innerHTML="";return}
  const months={};POOL.forEach(a=>{(months[a.date.slice(0,7)]??=[]).push(a)});
  $("#archBody").innerHTML=Object.entries(months).map(([ym,items])=>{
    const[y,m]=ym.split("-").map(Number);
    return `<div class="month"><h4>${S.lang==="en"?t("ym",{mon:MON_EN[m-1],y}):t("ym",{y,m})}<small>${t("lanePieces",{n:items.length})}</small></h4>
      <div class="toc">${items.map(a=>`<a href="${artUrl(a)}"><span>${short(a.date)}</span><span>${esc(a.title)}</span><span>${catName(a.cat)}</span></a>`).join("")}</div></div>`;
  }).join("");
}

function renderFeed(){
  const list=filtered();
  renderFeatured();
  $("#feed").innerHTML=SECTION==="paper"&&!S.q?"":S.view==="time"?renderTime(list):renderLanes(list);
  reveal();
}

/* 动效：卡片滚到眼前时依次淡入；封面柔光只在看得见时漂移（省电）。系统设置了「减少动态效果」就全部跳过 */
const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
const revealIO="IntersectionObserver" in window&&!RM?new IntersectionObserver(es=>es.forEach(e=>{
  const el=e.target;
  if(el.classList.contains("cover")){el.classList.toggle("live",e.isIntersecting);return}
  if(e.isIntersecting){el.classList.add("shown");revealIO.unobserve(el)}
}),{rootMargin:"0px 0px -6% 0px"}):null;
function reveal(){
  if(!revealIO)return;
  document.documentElement.classList.add("motion");
  $$(".card:not(.rv),.feat:not(.rv)").forEach(el=>{
    const sib=[...el.parentElement.children].indexOf(el);
    el.style.setProperty("--rv",Math.min(sib%6,5));el.classList.add("rv");revealIO.observe(el);
  });
  $$(".cover:not(.watched)").forEach(c=>{c.classList.add("watched");revealIO.observe(c)});
  /* 兜底：开始滚动 3 秒后检查一次，如果屏幕里还有没淡入的卡片（滚动监听失灵），就让所有卡片直接显示 */
  if(!reveal.armed){reveal.armed=true;addEventListener("scroll",()=>setTimeout(()=>{
    const stuck=$$(".rv:not(.shown)").some(el=>{const r=el.getBoundingClientRect();return r.top<innerHeight*.8&&r.bottom>0});
    if(stuck)document.documentElement.classList.add("rv-all");
  },3000),{once:true,passive:true})}
}
/* 从列表点进文章：标题用浏览器原生的页面过渡平滑地变成文章页的大标题（浏览器不支持就是普通跳转） */
function markTitle(el){
  const box=el.closest(".card,.feat");if(!box)return;
  $$("[style*=view-transition-name]").forEach(x=>x.style.viewTransitionName="");
  const h=box.querySelector("h3,h2");if(h)h.style.viewTransitionName="vt-title";
}
document.addEventListener("click",e=>{const el=e.target.closest(".card,.feat a");if(el)markTitle(el)},true);
window.addEventListener("pageshow",()=>$$("[style*=view-transition-name]").forEach(x=>x.style.viewTransitionName=""));

function renderAll(){renderStatic();if(LIST){renderFeed();renderArchive()}if(typeof syncSide==="function"&&booted)syncSide()}

/* =========================================================
   6. 主题
   ========================================================= */
/* 风格：雅致（默认，assets/themes/jade.css，限定在 html.style-jade 下）、鲜明（site.css 本身）或简约（coss ui 风格，assets/themes/coss.css，限定在 html.style-coss 下）。
   偏好里的 sv:2 表示已经有雅致风格之后保存的选择；更早保存的「鲜明」是当时的默认值，不算读者主动选的，按雅致处理 */
const STYLE_FONTS="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap";
function applyStyle(){
  const on=S.style==="coss";
  document.documentElement.classList.toggle("style-coss",on);
  document.documentElement.classList.toggle("style-jade",S.style==="jade");
  if(on&&!document.querySelector(`link[href="${STYLE_FONTS}"]`)){const l=document.createElement("link");l.rel="stylesheet";l.href=STYLE_FONTS;document.head.appendChild(l)}
}
function applyTheme(){
  const dark=S.theme==="dark"||(S.theme==="system"&&matchMedia("(prefers-color-scheme: dark)").matches);
  document.documentElement.classList.toggle("dark",dark);
}
matchMedia("(prefers-color-scheme: dark)").addEventListener("change",()=>{applyTheme();renderStatic()});

/* =========================================================
   7. 搜索弹窗（⌘K）
   ========================================================= */
let sAct=0;
function renderSearch(){
  const q=$("#sq").value.trim(), ql=q.toLowerCase();
  const has=(...xs)=>xs.some(x=>String(x||"").toLowerCase().includes(ql));
  const hl=s=>q?esc(s).replace(new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi"),m=>`<mark>${m}</mark>`):esc(s);
  const row=(href,tag,title,meta)=>`<a href="${href}"><span class="tag">${tag}</span><span class="t">${hl(title)}</span><span class="muted mono" style="font-size:12px">${meta||""}</span></a>`;
  let html="";
  if(!q){
    const hits=ARTICLES.slice(0,8);
    html=`<div class="grp">${t("recent")}</div>`+hits.map(a=>row(artUrl(a),catName(a.cat),a.title,short(a.date))).join("");
  }else{
    /* 分组搜：先学习方向，再解读、论文、课程、好文、灵感；标题、摘要、厂商都算；每组最多 4 条 */
    const F=DATA.find||{}, groups=[];
    const ah=ARTICLES.filter(a=>has(a.title,a.summary,a.co,catName(a.cat)));
    const by=k=>ah.filter(a=>k==="news"?!["paper","tutorial","pick"].includes(a.cat):a.cat===k);
    if(F.learn)groups.push([t("sLearn"),F.learn.filter(g=>has(g.t,g.s)).map(g=>row(`${HOME}l/${g.k}.html`,t("nLearn"),g.t,""))]);
    if(F.courses)groups.push([t("nCourses"),F.courses.filter(c=>has(c.t,c.s)).map(c=>row(`${HOME}c/${c.k}.html`,t("nCourses"),c.t,""))]);
    if(F.terms)groups.push([t("sTerms"),F.terms.filter(g=>has(g.t,g.s)).map(g=>row(`${HOME}glossary.html#t-${g.k}`,t("sTerm"),g.t,""))]);
    groups.push([t("sArticles"),by("news").map(a=>row(artUrl(a),catName(a.cat),a.title,short(a.date)))]);
    groups.push([t("nPapers"),by("paper").map(a=>row(artUrl(a),catName(a.cat),a.title,short(a.date)))]);
    groups.push([t("sLessons"),by("tutorial").map(a=>row(artUrl(a),catName(a.cat),a.title,""))]);
    groups.push([t("nPicks"),by("pick").map(a=>row(artUrl(a),catName(a.cat),a.title,short(a.date)))]);
    if(F.ideas)groups.push([t("nIdeas"),F.ideas.filter(it=>has(it.t,it.s)).map(it=>row(`${HOME}i/${it.id}.html`,t("nIdeas"),it.t,""))]);
    html=groups.filter(([,r])=>r.length).map(([h,r])=>`<div class="grp">${h}<small>${r.length}</small></div>`+r.slice(0,4).join("")).join("");
  }
  $("#sres").innerHTML=html||`<div class="empty" style="padding:24px">${t("empty")}</div>`;
  const items=$$("#sres a"); sAct=Math.min(sAct,Math.max(items.length-1,0)); items.forEach((a,i)=>a.classList.toggle("act",i===sAct));
}
function openSearch(){closeAll();$("#searchScrim").classList.add("show");$("#sq").value="";sAct=0;renderSearch();setTimeout(()=>$("#sq").focus(),20)}
function closeAll(){$$(".scrim").forEach(s=>s.classList.remove("show"));$("#themeMenu").classList.remove("show")}

/* =========================================================
   8. 事件
   ========================================================= */
/* 分享：手机（触屏）上用系统分享面板，里面有微信、X 等；电脑上展开菜单（X、复制链接、微信扫码） */
document.addEventListener("click",e=>{
  const open=e.target.closest("[data-share-open]"), box=e.target.closest("[data-share]");
  if(!box) $$(".share.open").forEach(s=>{s.classList.remove("open");s.querySelector("[data-share-open]").setAttribute("aria-expanded","false")});
  if(open){
    const d=box.dataset;
    if(navigator.share&&matchMedia("(pointer:coarse)").matches){navigator.share({title:d.title,text:d.text,url:d.url}).catch(()=>{});return}
    $$(".share.open").forEach(s=>{if(s!==box)s.classList.remove("open")});
    const on=box.classList.toggle("open");open.setAttribute("aria-expanded",on);return;
  }
  if(e.target.closest("[data-share-copy]")){
    const d=box.dataset, txt=`${d.title} ${d.url}`;
    const done=()=>{toast(S.lang==="en"?"Link copied":"链接已复制");box.classList.remove("open")};
    (navigator.clipboard?.writeText(txt)||Promise.reject()).then(done).catch(()=>{const t=document.createElement("textarea");t.value=txt;document.body.appendChild(t);t.select();try{document.execCommand("copy");done()}catch(_){}t.remove()});
  }
});
document.addEventListener("keydown",e=>{if(e.key==="Escape")$$(".share.open").forEach(s=>s.classList.remove("open"))});
/* 复制 Markdown：先取同目录下的 <slug>.md。Safari 要求在点击里同步交出剪贴板内容，所以优先用 ClipboardItem 包住还在下载的文本 */
document.addEventListener("click",e=>{
  const b=e.target.closest("[data-md-copy]"); if(!b) return;
  const src=b.dataset.mdCopy, en=S.lang==="en";
  const text=fetch(src).then(r=>{if(!r.ok)throw new Error(r.status);return r.text()});
  const done=()=>{toast(en?"Markdown copied":"已复制 Markdown");b.closest(".share")?.classList.remove("open")};
  const fail=()=>toast(en?"Couldn't copy. Try Download .md":"复制没成功，可以改用「下载 .md」");
  const legacy=()=>text.then(t=>{const ta=document.createElement("textarea");ta.value=t;document.body.appendChild(ta);ta.select();const ok=document.execCommand("copy");ta.remove();if(!ok)throw 0}).then(done).catch(fail);
  if(window.ClipboardItem&&navigator.clipboard?.write){
    navigator.clipboard.write([new ClipboardItem({"text/plain":text.then(t=>new Blob([t],{type:"text/plain"}))})]).then(done).catch(()=>navigator.clipboard.writeText?text.then(t=>navigator.clipboard.writeText(t)).then(done).catch(legacy):legacy());
  } else if(navigator.clipboard?.writeText) text.then(t=>navigator.clipboard.writeText(t)).then(done).catch(legacy);
  else legacy();
});

document.addEventListener("click",e=>{
  const el=e.target.closest("[data-cat],[data-view],[data-lang],[data-theme],[data-style],[data-open-search],[data-open-login],[data-subscribe],[data-todo],[data-home],[data-fake],[data-close],[data-tab],[data-tabto],[data-scroll],[data-cat-all],[data-goto],#loadMore,.card,#themeBtn");
  if(!e.target.closest(".theme-wrap")) $("#themeMenu").classList.remove("show");
  if(!el) return;
  const d=el.dataset;
  if(el.classList.contains("card")){location.href=el.dataset.href;return}
  if(el.id==="themeBtn"){$("#themeMenu").classList.toggle("show");return}
  if(el.id==="loadMore"){S.shown+=SITE.pageSize;renderFeed();return}
  e.preventDefault?.();
  if(d.cat){S.cat=d.cat;S.shown=SITE.pageSize;renderStatic();renderFeed();return}
  if(d.catAll){S.cat=d.catAll;S.view="time";S.shown=SITE.pageSize;save();renderStatic();renderFeed();$(".filters").scrollIntoView({behavior:"smooth"});return}
  if(d.view){S.view=d.view;save();renderStatic();renderFeed();return}
  if(d.lang){S.lang=d.lang;save();renderAll();return}
  if(d.theme){S.theme=d.theme;save();applyTheme();renderStatic();return}
  if(d.style){S.style=d.style;save();applyStyle();renderStatic();return}
  if("openSearch" in d){openSearch();return}
  if("subscribe" in d){toast(t("demo"));return}
  if("todo" in d){toast(t("todo"));return}
  if("close" in d){closeAll();return}
  if(d.goto){document.getElementById(d.goto)?.scrollIntoView({behavior:"smooth",block:"start"});return}
  if(d.scroll){const tr=el.closest(".lane").querySelector(".track");tr.scrollBy({left:tr.clientWidth*.9*(+d.scroll)});return}
  if("home" in d){if(!LIST||TOPIC||SECTION){location.href=HOME+"index.html";return}  /* 只有首页本身才原地回到顶部；论文精读页、专题页要真的跳回首页 */window.scrollTo({top:0,behavior:"smooth"});document.body.classList.remove("side-open");return}
});
document.addEventListener("keydown",e=>{
  if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==="k"){e.preventDefault();openSearch();return}
  if(e.key==="Escape"){closeAll();document.body.classList.remove("side-open");return}
  if(e.key==="Enter"&&e.target.classList?.contains("card")){location.href=e.target.dataset.href}
  if($("#searchScrim").classList.contains("show")){
    const items=$$("#sres a");
    if(e.key==="ArrowDown"){e.preventDefault();sAct=Math.min(sAct+1,items.length-1);items.forEach((a,i)=>a.classList.toggle("act",i===sAct));items[sAct]?.scrollIntoView({block:"nearest"})}
    if(e.key==="ArrowUp"){e.preventDefault();sAct=Math.max(sAct-1,0);items.forEach((a,i)=>a.classList.toggle("act",i===sAct));items[sAct]?.scrollIntoView({block:"nearest"})}
    if(e.key==="Enter"&&items[sAct]){e.preventDefault();location.href=items[sAct].getAttribute("href");closeAll()}
  }
});
$$(".scrim").forEach(s=>s.addEventListener("click",e=>{if(e.target===s)closeAll()}));
$("#sres").addEventListener("click",e=>{if(e.target.closest("a"))closeAll()});
$("#sq").addEventListener("input",()=>{sAct=0;renderSearch()});
let qT;if(LIST)$("#q").addEventListener("input",e=>{clearTimeout(qT);qT=setTimeout(()=>{S.q=e.target.value;S.shown=SITE.pageSize;renderFeed()},120)});
if(LIST)$("#archive").addEventListener("toggle",renderArchive);
/* 论文精读页「按时间看全部」：先把页面最底下的目录展开、填好，再滚过去（不然页面还不够长，滚不到位） */
const openArchive=()=>{const d=$("#archive");d.open=true;renderArchive();d.scrollIntoView({block:"start",behavior:"auto"});$("#archive summary").focus({preventScroll:true})};
document.addEventListener("click",e=>{if(e.target.closest("[data-open-archive]")){e.preventDefault();history.replaceState(null,"","#archive");openArchive()}});
if(LIST&&SECTION==="paper"&&location.hash==="#archive")openArchive();
/* 侧栏：窄屏是抽屉；宽屏点按钮在“图标 + 文字”和“只留图标”之间切换（⌘\ 或 Ctrl+\ 也可以） */
let booted=false;
const HTML=document.documentElement, isMini=()=>HTML.classList.contains("side-mini");
const MAC=/Mac|iPhone|iPad/.test(navigator.platform||"");
const sideLabel=el=>(el.querySelector("span:not(.tp-mark)")||el).textContent.trim();
function syncSide(){
  const m=isMini(), b=$("#closeSide"), k=MAC?"⌘\\":"Ctrl+\\";
  b.setAttribute("aria-expanded",String(!m));
  b.setAttribute("aria-label",t(m?"sideExpand":"sideCollapse"));
  b.dataset.tip=t(m?"sideExpand":"sideCollapse")+"  "+k;
  // 折叠后文字看不见，给链接补上可读名称
  $$(".side-nav a,.side-search,.side-foot .btn").forEach(a=>{if(m)a.setAttribute("aria-label",sideLabel(a));else a.removeAttribute("aria-label")});
}
function setMini(on){HTML.classList.toggle("side-mini",on);S.side=on?"mini":"full";save();syncSide();hideTip()}
const tip=document.createElement("div");tip.className="side-tip";tip.setAttribute("aria-hidden","true");document.body.appendChild(tip);
function hideTip(){tip.classList.remove("show")}
function showTip(el){
  if(innerWidth<=860)return;
  const txt=el.dataset.tip||(isMini()?sideLabel(el):"");
  if(!txt){hideTip();return}
  const r=el.getBoundingClientRect();
  tip.textContent=txt;tip.style.top=(r.top+r.height/2)+"px";tip.style.left=(r.right+8)+"px";tip.classList.add("show");
}
const tipTarget=e=>e.target.closest?.(".side-nav a,.side-search,.side-foot .btn,#closeSide");
$(".side").addEventListener("mouseover",e=>{const el=tipTarget(e);el?showTip(el):hideTip()});
$(".side").addEventListener("mouseleave",hideTip);
$(".side").addEventListener("focusin",e=>{const el=tipTarget(e);if(el&&el.matches(":focus-visible"))showTip(el)});
$(".side").addEventListener("focusout",hideTip);
$(".side-nav").addEventListener("scroll",hideTip,{passive:true});
addEventListener("keydown",e=>{if(e.key==="\\"&&(e.metaKey||e.ctrlKey)&&innerWidth>860){e.preventDefault();setMini(!isMini())}});
$("#closeSide").addEventListener("click",()=>{if(innerWidth<=860)document.body.classList.remove("side-open");else setMini(!isMini())});
$("#openSide").addEventListener("click",()=>{if(innerWidth<=860)document.body.classList.add("side-open");else document.body.classList.remove("side-off")});
$("#sideScrim").addEventListener("click",()=>document.body.classList.remove("side-open"));
$("#toTop").addEventListener("click",()=>window.scrollTo({top:0,behavior:"smooth"}));
addEventListener("scroll",()=>$("#toTop").classList.toggle("show",scrollY>900),{passive:true});

/* 启动 */
applyTheme();
applyStyle();
booted=true;  /* 侧栏的名称和提示由 renderAll 里的 syncSide 补上（含首屏前已恢复的收起状态） */
renderAll();
/* X 官方帖子卡片：快滚到眼前才加载 platform.x.com 的脚本，深浅色跟随本站 */
(()=>{const xs=$$(".x-embed blockquote.twitter-tweet");if(!xs.length)return;
  const go=()=>{xs.forEach(b=>b.dataset.theme=document.documentElement.classList.contains("dark")?"dark":"light");
    if(document.getElementById("x-widgets"))return;const s=document.createElement("script");s.id="x-widgets";s.async=true;s.charset="utf-8";s.src="https://platform.x.com/widgets.js";document.body.appendChild(s)};
  if(!("IntersectionObserver" in window))return go();
  const io=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){io.disconnect();go()}},{rootMargin:"600px 0px"});xs.forEach(b=>io.observe(b));
})();

/* 小白版的连接线：宽屏时旁注在正文左侧空白，从每条旁注画一条线连到它解释的那一块（合并的卡里每一条各连一根）；悬停时高亮这一对 */
(function(){
  const wraps=$$(".pl-wrap"),reader=$("#reader");if(!wraps.length||!reader)return;
  const mq=matchMedia("(min-width:1560px)"),NS="http://www.w3.org/2000/svg";
  let layer;
  const pairs=()=>wraps.map(w=>{
    const id=w.dataset.pl,blk=[...w.children].find(x=>!x.matches(".plain"));
    const note=w.classList.contains("pl-grouped")?$(`.pl-item[data-pl="${id}"]`):w.querySelector(":scope>.plain");
    return{id,w,blk,note};
  }).filter(x=>x.blk&&x.note);
  function draw(){
    layer?.remove();layer=null;
    if(!mq.matches)return;
    const R=reader.getBoundingClientRect();
    layer=document.createElementNS(NS,"svg");layer.setAttribute("class","pl-layer");layer.setAttribute("aria-hidden","true");
    let html="";
    pairs().forEach(({id,blk,note})=>{
      const card=note.closest(".plain")||note,C=card.getBoundingClientRect(),N=note.getBoundingClientRect(),B=blk.getBoundingClientRect();
      if(!N.height||!B.height)return;
      const x1=C.right-R.left,y1=N.top-R.top+(note===card?22:16),x2=B.left-R.left,y2=B.top-R.top+Math.min(26,B.height/2),dx=x2-x1;
      if(dx<8)return;
      html+=`<g data-pl="${id}"><path d="M${x1} ${y1} C${x1+dx*.55} ${y1} ${x2-dx*.45} ${y2} ${x2-4} ${y2}"/><circle cx="${x1+3}" cy="${y1}" r="3"/><circle cx="${x2-4}" cy="${y2}" r="4"/></g>`;
    });
    layer.innerHTML=html;reader.appendChild(layer);
  }
  function hot(id,on){
    layer?.querySelector(`g[data-pl="${id}"]`)?.classList.toggle("hot",on);
    const w=$(`.pl-wrap[data-pl="${id}"]`);w?.classList.toggle("pl-hot",on);
    (w?.classList.contains("pl-grouped")?$(`.pl-item[data-pl="${id}"]`):w?.querySelector(":scope>.plain"))?.classList.toggle("hot",on);
  }
  pairs().forEach(({id,blk,note})=>[blk,note].forEach(el=>{el.addEventListener("mouseenter",()=>hot(id,true));el.addEventListener("mouseleave",()=>hot(id,false))}));
  let t;const later=()=>{clearTimeout(t);t=setTimeout(draw,60)};
  draw();addEventListener("resize",later);mq.addEventListener?.("change",later);
  $$(".plain img").forEach(i=>i.complete||i.addEventListener("load",later));
  document.fonts?.ready.then(later);
  if(window.ResizeObserver)new ResizeObserver(later).observe(reader);
})();

/* =========================================================
   文章目录：宽屏固定在正文右侧，窄屏收成顶栏下的一条（点开是下拉目录）；
   跟着阅读位置高亮当前小节，并显示阅读进度。原来正文上方那排目录按钮只在窄屏留着
   ========================================================= */
(function(){
  const reader=$("#reader"), secs=$$(".reader h2.sec");
  if(!reader||secs.length<2)return;
  const en=document.documentElement.lang==="en"||S.lang==="en";
  const items=secs.map((h,i)=>{const n=h.querySelector("span")?.textContent.trim()||String(i+1).padStart(2,"0");const st=h.querySelector(".stamp")?.textContent||"";return{id:h.id,n,t:h.textContent.replace(n,"").replace(st,"").trim()}});
  const list=`<ol>${items.map(x=>`<li><button data-goto="${x.id}"><span>${esc(x.n)}</span><b>${esc(x.t)}</b></button></li>`).join("")}</ol>`;
  const rail=document.createElement("nav");rail.className="rail";rail.setAttribute("aria-label",en?"Contents":"目录");
  rail.innerHTML=`<div class="rail-h"><span>${en?"Contents":"目录"}</span><em></em></div><div class="rail-p"><i></i></div>${list}`;
  const bar=document.createElement("nav");bar.className="tocbar";bar.setAttribute("aria-label",en?"Contents":"目录");
  bar.innerHTML=`<button class="tocbar-b" aria-expanded="false"><span class="tocbar-n"></span><b class="tocbar-t"></b><svg class="i"><use href="#i-chev-r"/></svg></button><div class="tocbar-l">${list}</div><div class="rail-p"><i></i></div>`;
  document.body.append(rail,bar);
  const toggleBar=open=>{bar.classList.toggle("open",open);bar.querySelector(".tocbar-b").setAttribute("aria-expanded",open)};
  bar.addEventListener("click",e=>{if(e.target.closest(".tocbar-b"))toggleBar(!bar.classList.contains("open"));else if(e.target.closest("[data-goto]"))toggleBar(false)});
  document.addEventListener("click",e=>{if(!e.target.closest(".tocbar"))toggleBar(false)});

  /* 放哪：目录要有 200px 宽才放得下完整的小节标题（RAIL 含两侧留白）。正文右边留得出就放右边；
     留不出但屏幕够宽，就把正文往左挪；再窄就用顶栏下那一条，免得目录被挤成一列四五个字 */
  const RAIL=236;
  function layout(){
    reader.style.marginLeft="";
    const vw=document.documentElement.clientWidth;
    let mode="bar";
    if(vw>=1100){
      let r=reader.getBoundingClientRect(),room=vw-(r.right-48)-40;
      if(room<RAIL){
        const main=$("main").getBoundingClientRect(),need=RAIL-room,left=r.left-main.left;
        if(left-need>=24){reader.style.marginLeft=(left-need)+"px";r=reader.getBoundingClientRect();room=vw-(r.right-48)-40}
      }
      if(room>=RAIL){mode="rail";rail.style.left=(r.right-48+40)+"px";rail.style.width=Math.min(260,room-36)+"px"}
    }
    if(mode!=="rail")reader.style.marginLeft="";
    document.body.classList.toggle("rail-on",mode==="rail");
    document.body.classList.toggle("tocbar-on",mode==="bar");
    spy();
  }
  let cur=-1;
  function spy(){
    let k=0;secs.forEach((h,i)=>{if(h.getBoundingClientRect().top<150)k=i});
    const r=reader.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/Math.max(1,r.height-innerHeight)));
    document.body.style.setProperty("--read",(p*100).toFixed(1)+"%");
    bar.classList.toggle("show",secs[0].getBoundingClientRect().top<120);
    if(k===cur)return;cur=k;
    [rail,bar].forEach(n=>n.querySelectorAll("li").forEach((li,i)=>li.classList.toggle("on",i===k)));
    rail.querySelector(".rail-h em").textContent=`${items[k].n} / ${items.at(-1).n}`;
    bar.querySelector(".tocbar-n").textContent=items[k].n;bar.querySelector(".tocbar-t").textContent=items[k].t;
    const li=rail.querySelectorAll("li")[k],box=rail;   /* 目录本身很长时，让当前小节留在目录的可见范围里 */
    if(li&&box.scrollHeight>box.clientHeight){const t=li.offsetTop-box.clientHeight/2;box.scrollTo({top:t,behavior:"smooth"})}
  }
  let tick=false;
  addEventListener("scroll",()=>{if(!tick){tick=true;requestAnimationFrame(()=>{tick=false;spy()})}},{passive:true});
  addEventListener("resize",layout);
  if(window.ResizeObserver)new ResizeObserver(()=>layout()).observe($("main"));
  layout();
})();


/* 边做边学的「看过」：打开过的文章和灵感记在读者自己的浏览器里，边做边学页据此打勾（站内只存 a:<slug> / i:<id>，外部资料由 learn.js 存 u:<编号>，最多 800 条） */
(function(){var m=location.pathname.match(/\/(a|i)\/([^\/]+)\.html$/);if(!m)return;
  try{var k=m[1]+":"+decodeURIComponent(m[2]),L=JSON.parse(localStorage.getItem("lj-read")||"[]");if(L.indexOf(k)<0){L.push(k);if(L.length>800)L=L.slice(-800);localStorage.setItem("lj-read",JSON.stringify(L))}}catch(e){}})();
