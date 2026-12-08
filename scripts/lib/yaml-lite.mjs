/* 极简 YAML 解析：只认 ai-deadlines 数据里用到的写法
   （缩进的映射和列表、单双引号字符串、[]、跨行的普通字符串）。不是通用 YAML 解析器。 */
const KEY = /^([A-Za-z_][\w-]*):(?:\s+(.*))?$/;

function scalar(s) {
  s = s.trim();
  if (s === "" || s === "~" || s === "null") return null;
  if (s === "[]") return [];
  if (s === "{}") return {};
  if (s.startsWith("'") && s.endsWith("'") && s.length > 1) return s.slice(1, -1).replace(/''/g, "'");
  if (s.startsWith('"') && s.endsWith('"') && s.length > 1) return s.slice(1, -1).replace(/\\"/g, '"').replace(/\\\\/g, "\\");
  if (s === "true") return true;
  if (s === "false") return false;
  if (/^-?\d+(\.\d+)?$/.test(s)) return Number(s);
  return s.replace(/\s+#.*$/, "");
}

export function parseYaml(text) {
  const lines = String(text).replace(/\r/g, "").split("\n")
    .filter(l => l.trim() && !/^\s*#/.test(l))
    .map(l => ({ ind: l.match(/^ */)[0].length, s: l.trim() }));
  let i = 0;

  /* 普通字符串可以折到下一行：缩进更深、又不是键也不是列表项的行，都接到前一个值后面 */
  const cont = (base, ind) => {
    while (i < lines.length && lines[i].ind > ind && !KEY.test(lines[i].s) && !lines[i].s.startsWith("- ")) base += " " + lines[i++].s;
    return base;
  };

  function block(ind) {
    if (i >= lines.length) return null;
    return lines[i].s.startsWith("- ") || lines[i].s === "-" ? list(ind) : map(ind);
  }
  function list(ind) {
    const out = [];
    while (i < lines.length && lines[i].ind === ind && (lines[i].s.startsWith("- ") || lines[i].s === "-")) {
      const rest = lines[i].s.slice(2).trim();
      if (KEY.test(rest)) { lines[i] = { ind: ind + 2, s: rest }; out.push(map(ind + 2)); }
      else { i++; out.push(scalar(cont(rest, ind))); }
    }
    return out;
  }
  function map(ind) {
    const out = {};
    while (i < lines.length && lines[i].ind === ind) {
      const m = lines[i].s.match(KEY);
      if (!m) break;
      i++;
      const [, k, v] = m;
      if (v != null && v !== "") { out[k] = scalar(cont(v, ind)); continue; }
      const nx = lines[i];
      if (nx && (nx.ind > ind || (nx.ind === ind && nx.s.startsWith("- ")))) out[k] = block(nx.ind);
      else out[k] = null;
    }
    return out;
  }
  return block(lines.length ? lines[0].ind : 0);
}
