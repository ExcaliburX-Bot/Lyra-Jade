// 打印来源网址的 sha（data 分支 sources/<sha>.txt 的文件名）：node tools/check/sha.mjs <url>
import { sha } from "../../scripts/lib/text.mjs";
console.log(sha(process.argv[2]));
