/* 把 content/en 里已翻好的课程标题统一成「<系列短名>, lesson N: <标题>」（规则见 scripts/lib/tutorials.mjs 的 tutorialTitleEn）。
   用法：node tools/tutorial/en_titles.mjs        只改标题，不动别的；以后新翻的课由翻译流程自动统一 */
import fs from "node:fs";
import path from "node:path";
import { ROOT, CONTENT_EN } from "../../scripts/lib/paths.mjs";
import { tutorialTitleEn } from "../../scripts/lib/tutorials.mjs";
const series = JSON.parse(fs.readFileSync(path.join(ROOT, "content/tutorials.en.json"), "utf8")).series;
let n = 0;
for (const f of fs.readdirSync(CONTENT_EN).filter(f => /^tut-.*\.json$/.test(f))) {
  const p = path.join(CONTENT_EN, f), raw = fs.readFileSync(p, "utf8"), a = JSON.parse(raw);
  const t = tutorialTitleEn(a.title, a.slug, series);
  if (t === a.title) continue;
  console.log(`${a.title}\n  → ${t}`);
  fs.writeFileSync(p, raw.replace(JSON.stringify(a.title), JSON.stringify(t)));
  n++;
}
console.log(`改了 ${n} 个标题`);
