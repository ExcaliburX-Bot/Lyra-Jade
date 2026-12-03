import { test } from "node:test";
import assert from "node:assert/strict";
import { coverObject, OBJECTS } from "../scripts/lib/cover-object.mjs";

test("封面物件：按标题挑，越具体的优先", () => {
  assert.equal(coverObject({ title: "Qwen-Audio-3.1-Live 上架：实时全双工语音" }), "wave");
  assert.equal(coverObject({ title: "NVIDIA 本地 AI 更新：8 台 DGX Spark 组集群" }), "chip");
  assert.equal(coverObject({ title: "OpenAI 与思科开源 Shirudo：补丁没打完，先挡攻击" }), "shield");
  assert.equal(coverObject({ title: "谷歌发布 gwscli：AI 代理一句话查日程" }), "robot");
  assert.equal(coverObject({ title: "Granite Docling V2 发布：单 GPU 转文档" }), "docs");
});

test("封面物件：不被单词里的片段误伤", () => {
  assert.notEqual(coverObject({ title: "Kari Briski：开放模型正改变软件开发" }), "shield");      // Briski 里的 risk
  assert.notEqual(coverObject({ title: "The King's Trust 与 OpenAI 启动合作" }), "code");       // Trust 里的 Rust
  assert.equal(coverObject({ category: "paper", title: "精读《CLIP》：用 4 亿对网络图文教会模型看图" }), "lens"); // CLIP 里的 CLI
  assert.notEqual(coverObject({ category: "paper", title: "精读《PPO》：强化学习从此好写又稳定" }), "flask"); // 强化学习里的化学
});

test("封面物件：栏目兜底、哈希轮换、手动覆盖", () => {
  assert.equal(coverObject({ category: "paper", title: "精读《某论文》：一句话" }), "book");
  assert.equal(coverObject({ category: "biz", title: "某公司的新消息" }), "coin");
  const k = coverObject({ category: "product", slug: "x", title: "某某" });
  assert.ok(["orb", "cube", "nodes"].includes(k));
  assert.equal(coverObject({ title: "语音", cover_object: "chip" }), "chip");
  assert.equal(coverObject({ title: "语音", cover_object: "不存在" }), "wave");
  assert.equal(new Set(OBJECTS.map(o => o.k)).size, OBJECTS.length);
});
