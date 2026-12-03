/* =========================================================
   封面配图：主题物件 + 等高线纹理（雅致风格用；其他风格用 CSS 隐藏）
   - 物件：玉石 / 磨砂玻璃质感的半立体 SVG，22 种。每篇用哪个在构建时定好（scripts/lib/cover-object.mjs，字段 ob）。
   - 颜色全部取自封面上的 CSS 变量：--ga 强调色、--gi 文字色、--k1 / --k2 柔光色、--hl 高光，
     所以同一个物件放在不同色系的封面上会自动换色。
   - 纹理：按文章哈希生成一组扭曲的同心环，像玉石纹路或等高线。
   新增物件：在 OBJ 里加一个同名函数，再到 cover-object.mjs 里加匹配规则。
   ========================================================= */
(function () {
  "use strict";
  let uid = 0;
  const A = "var(--ga)", I = "var(--gi)", K = "var(--k1)", K2 = "var(--k2)", HL = "var(--hl)";
  const sa = (c, o) => `style="fill:${c}"${o != null ? ` fill-opacity="${o}"` : ""}`;          // 填色（CSS 变量要写在 style 里）
  const ss = (c, w, o) => `style="stroke:${c}" stroke-width="${w}"${o != null ? ` stroke-opacity="${o}"` : ""} fill="none" stroke-linecap="round" stroke-linejoin="round"`;

  /* 每个物件共用的一套渐变：f 面（高光→柔光）、a 强调（半透明→实色）、g 玻璃（竖向）、s 地面投影 */
  const defs = id => `<defs>
    <linearGradient id="f${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:${HL}"/><stop offset="1" style="stop-color:${K}"/></linearGradient>
    <linearGradient id="f2${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:${HL}"/><stop offset="1" style="stop-color:${K2}"/></linearGradient>
    <linearGradient id="a${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:${A}" stop-opacity=".55"/><stop offset="1" style="stop-color:${A}"/></linearGradient>
    <linearGradient id="av${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:${A}"/><stop offset="1" style="stop-color:${A}" stop-opacity=".45"/></linearGradient>
    <linearGradient id="g${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:${HL}" stop-opacity=".95"/><stop offset="1" style="stop-color:${K}" stop-opacity=".75"/></linearGradient>
    <radialGradient id="o${id}" cx=".35" cy=".3" r=".75"><stop offset="0" style="stop-color:${HL}"/><stop offset=".45" style="stop-color:${K}"/><stop offset="1" style="stop-color:${A}"/></radialGradient>
    <radialGradient id="s${id}"><stop offset="0" stop-color="#000" stop-opacity=".2"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
  </defs>`;
  const ground = (id, rx = 62, cy = 136, cx = 100) => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${rx / 6}" fill="url(#s${id})"/>`;
  const F = id => `url(#f${id})`, F2 = id => `url(#f2${id})`, AG = id => `url(#a${id})`, AV = id => `url(#av${id})`, G = id => `url(#g${id})`, O = id => `url(#o${id})`;
  /* 平面形状做出厚度：后面一层强调色错开几像素，前面一层玻璃面 */
  const slab = (id, d, dx = 6, dy = 7, front = G(id)) =>
    `<path d="${d}" transform="translate(${dx} ${dy})" fill="${AG(id)}"/><path d="${d}" fill="${front}" stroke="${HL}" stroke-width="1.2"/>`;
  /* 等轴测方块：顶面中心 (cx,cy)，半宽 w、半深 h，高 t */
  const iso = (id, cx, cy, w, h, t, top = F(id), op = 1) =>
    `<path d="M${cx - w} ${cy} L${cx} ${cy + h} L${cx} ${cy + h + t} L${cx - w} ${cy + t}Z" ${sa(A, .45 * op)}/>
     <path d="M${cx + w} ${cy} L${cx} ${cy + h} L${cx} ${cy + h + t} L${cx + w} ${cy + t}Z" ${sa(A, .72 * op)}/>
     <path d="M${cx} ${cy - h} L${cx + w} ${cy} L${cx} ${cy + h} L${cx - w} ${cy}Z" fill="${top}" stroke="${HL}" stroke-width="1"/>`;
  const shine = (x, y, w) => `<path d="M${x} ${y} h${w}" ${ss(HL, 3, .85)}/>`;

  const OBJ = {
    chip: id => `${ground(id, 70, 130)}
      ${iso(id, 100, 72, 60, 32, 13)}
      ${[0, 1, 2, 3, 4].map(i => `<path d="M${52 + i * 10} ${82 + i * 5.3} l-6 3" ${ss(A, 1.6, .6)}/><path d="M${148 - i * 10} ${82 + i * 5.3} l6 3" ${ss(A, 1.6, .85)}/>`).join("")}
      <ellipse cx="100" cy="72" rx="40" ry="22" ${sa(A, .18)}/>
      <path d="M100 56 L130 72 L100 88 L70 72Z" fill="${AG(id)}"/>
      <path d="M100 56 L130 72 L100 62 L70 72Z" ${sa(HL, .35)}/>
      <path d="M86 72 h28 M93 68 h14 M93 76 h14" ${ss(HL, 1.2, .75)}/>`,

    bubble: id => `${ground(id, 64, 136, 104)}
      ${slab(id, "M72 30 h76 a20 20 0 0 1 20 20 v32 a20 20 0 0 1 -20 20 h-40 l-18 16 v-16 h-18 a20 20 0 0 1 -20 -20 v-32 a20 20 0 0 1 20 -20Z", -20, 14)}
      ${shine(70, 37, 58)}
      <circle cx="90" cy="66" r="5" ${sa(A)}/><circle cx="110" cy="66" r="5" ${sa(A, .7)}/><circle cx="130" cy="66" r="5" ${sa(A, .45)}/>`,

    docs: id => {
      const sheet = (rot, dx, dy, op, lines) => `<g transform="translate(${dx} ${dy}) rotate(${rot} 100 80)" opacity="${op}">
        <rect x="62" y="22" width="76" height="98" rx="8" fill="${F2(id)}" stroke="${HL}" stroke-width="1"/>
        ${lines ? `<rect x="72" y="34" width="30" height="6" rx="3" ${sa(A)}/>` + [54, 48, 56, 40, 52, 30].map((w, i) => `<rect x="72" y="${50 + i * 10}" width="${w}" height="3.5" rx="1.75" ${sa(I, .22)}/>`).join("") : ""}</g>`;
      return `${ground(id, 60, 138)}${sheet(-14, -16, 8, .55)}${sheet(-5, -6, 4, .85)}${sheet(6, 6, 0, 1, true)}`;
    },

    layers: id => `${ground(id, 72, 140)}
      ${iso(id, 100, 104, 60, 32, 8, F(id), .8)}${iso(id, 100, 80, 60, 32, 8, F(id), .9)}${iso(id, 100, 56, 60, 32, 8, AG(id))}
      <path d="M100 32 L130 48 L100 64 L70 48Z" ${sa(HL, .28)}/>`,

    orb: id => `${ground(id, 52, 136)}
      <ellipse cx="100" cy="76" rx="74" ry="20" ${ss(A, 1.5, .35)} transform="rotate(-14 100 76)"/>
      <circle cx="100" cy="74" r="44" fill="${O(id)}"/>
      <ellipse cx="86" cy="54" rx="16" ry="9" ${sa(HL, .55)} transform="rotate(-25 86 54)"/>
      <path d="M27 92 A74 20 -14 0 0 173 60" ${ss(A, 2)}/>
      <circle cx="168" cy="62" r="6" ${sa(A)}/>`,

    wave: id => `${ground(id, 78, 132)}
      <rect x="22" y="38" width="156" height="84" rx="42" fill="${G(id)}" stroke="${HL}" stroke-width="1.2"/>
      ${shine(46, 44, 108)}
      ${[18, 30, 46, 62, 40, 72, 54, 34, 58, 26, 40, 20].map((h, i) => `<rect x="${43 + i * 10}" y="${80 - h / 2}" width="5" height="${h}" rx="2.5" fill="${AV(id)}"/>`).join("")}`,

    shield: id => `${ground(id, 52, 140)}
      ${slab(id, "M100 22 L144 38 V76 C144 104 124 120 100 132 C76 120 56 104 56 76 V38 Z", 6, 6)}
      <path d="M100 30 L136 43 V60" ${ss(HL, 3, .7)}/>
      <path d="M82 78 L96 92 L120 64" ${ss(A, 7)}/>`,

    film: id => `${ground(id, 66, 136)}
      ${slab(id, "M46 40 h108 a10 10 0 0 1 10 10 v62 a10 10 0 0 1 -10 10 h-108 a10 10 0 0 1 -10 -10 v-62 a10 10 0 0 1 10 -10Z", 7, -8, F(id))}
      ${[0, 1, 2, 3, 4, 5, 6, 7].map(i => `<rect x="${46 + i * 14}" y="45" width="7" height="5" rx="1.5" ${sa(A, .5)}/><rect x="${46 + i * 14}" y="112" width="7" height="5" rx="1.5" ${sa(A, .5)}/>`).join("")}
      <circle cx="100" cy="81" r="20" ${sa(A, .16)}/>
      <path d="M93 69 L115 81 L93 93Z" ${sa(A)}/>`,

    lens: id => `${ground(id, 54, 138)}
      <circle cx="106" cy="82" r="48" fill="${AG(id)}"/>
      <circle cx="100" cy="76" r="48" fill="${F(id)}" stroke="${HL}" stroke-width="1.2"/>
      <circle cx="100" cy="76" r="36" ${ss(A, 3, .55)}/>
      <circle cx="100" cy="76" r="28" fill="${O(id)}"/>
      <circle cx="100" cy="76" r="14" ${sa(A, .85)}/>
      <circle cx="92" cy="68" r="5" ${sa(HL, .85)}/><circle cx="110" cy="86" r="2.5" ${sa(HL, .6)}/>`,

    flask: id => `${ground(id, 56, 140)}
      <clipPath id="c${id}"><path d="M88 26 h24 v6 h-4 v26 l28 46 a10 10 0 0 1 -9 15 h-54 a10 10 0 0 1 -9 -15 l28 -46 v-26 h-4 z"/></clipPath>
      ${slab(id, "M88 26 h24 v6 h-4 v26 l28 46 a10 10 0 0 1 -9 15 h-54 a10 10 0 0 1 -9 -15 l28 -46 v-26 h-4 z", 6, 5)}
      <g clip-path="url(#c${id})"><path d="M50 90 C70 82 84 98 104 90 S136 84 150 90 V130 H50Z" fill="${AV(id)}"/></g>
      <circle cx="94" cy="104" r="4" ${sa(HL, .8)}/><circle cx="108" cy="96" r="2.5" ${sa(HL, .7)}/><circle cx="102" cy="112" r="3" ${sa(HL, .6)}/>
      <path d="M95 36 v22" ${ss(HL, 3, .7)}/>`,

    robot: id => `${ground(id, 58, 138)}
      <path d="M100 30 v14" ${ss(A, 3)}/><circle cx="100" cy="27" r="6" ${sa(A)}/>
      <rect x="48" y="64" width="10" height="26" rx="5" ${sa(A, .7)}/><rect x="142" y="64" width="10" height="26" rx="5" ${sa(A, .7)}/>
      ${slab(id, "M78 44 h44 a22 22 0 0 1 22 22 v26 a22 22 0 0 1 -22 22 h-44 a22 22 0 0 1 -22 -22 v-26 a22 22 0 0 1 22 -22Z", 5, 6)}
      <rect x="68" y="60" width="64" height="30" rx="15" fill="${AG(id)}"/>
      <circle cx="86" cy="75" r="6" ${sa(HL)}/><circle cx="114" cy="75" r="6" ${sa(HL)}/>
      ${shine(80, 50, 40)}
      <path d="M90 102 h20" ${ss(A, 2.5, .6)}/>`,

    search: id => `${ground(id, 60, 140)}
      <path d="M116 96 L146 126" ${ss(A, 16)}/><path d="M116 96 L146 126" ${ss(HL, 4, .45)}/>
      <circle cx="94" cy="72" r="40" fill="${G(id)}"/>
      <circle cx="94" cy="72" r="40" ${ss(A, 10)}/>
      <circle cx="94" cy="72" r="40" ${ss(HL, 1.5, .8)}/>
      <path d="M72 58 A26 26 0 0 1 92 46" ${ss(HL, 4, .9)}/>
      <path d="M80 80 h28 M80 90 h18" ${ss(A, 3, .5)}/>`,

    code: id => `${ground(id, 70, 138)}
      ${slab(id, "M48 32 h104 a10 10 0 0 1 10 10 v74 a10 10 0 0 1 -10 10 h-104 a10 10 0 0 1 -10 -10 v-74 a10 10 0 0 1 10 -10Z", 7, 7, F(id))}
      <path d="M38 50 h124" ${ss(HL, 1, .9)}/>
      <circle cx="52" cy="41" r="3" ${sa(A)}/><circle cx="62" cy="41" r="3" ${sa(A, .6)}/><circle cx="72" cy="41" r="3" ${sa(A, .3)}/>
      <path d="M78 74 l-12 12 l12 12 M122 74 l12 12 l-12 12" ${ss(A, 4.5)}/>
      <path d="M106 68 l-12 36" ${ss(A, 4.5, .6)}/>`,

    coin: id => {
      const c = (cx, cy, op = 1) => `<path d="M${cx - 36} ${cy} v11 a36 13 0 0 0 72 0 v-11Z" ${sa(A, .75 * op)}/>
        <ellipse cx="${cx}" cy="${cy}" rx="36" ry="13" fill="${F(id)}" stroke="${HL}" stroke-width="1"/>
        <ellipse cx="${cx}" cy="${cy}" rx="24" ry="8" ${ss(A, 1.6, .55)}/>`;
      return `${ground(id, 66, 136)}${c(94, 112, .9)}${c(102, 96, .95)}${c(96, 80)}${c(104, 64)}
        <path d="M96 60 h16" ${ss(A, 3, .8)}/>`;
    },

    globe: id => `${ground(id, 52, 138)}
      <circle cx="100" cy="76" r="46" fill="${O(id)}"/>
      <ellipse cx="100" cy="76" rx="20" ry="46" ${ss(A, 1.6, .5)}/>
      <ellipse cx="100" cy="76" rx="38" ry="46" ${ss(A, 1.2, .35)}/>
      <path d="M54 76 h92 M60 54 h80 M60 98 h80" ${ss(A, 1.3, .4)}/>
      <ellipse cx="84" cy="54" rx="15" ry="8" ${sa(HL, .55)} transform="rotate(-25 84 54)"/>
      <ellipse cx="100" cy="76" rx="70" ry="16" ${ss(A, 2, .7)} transform="rotate(-18 100 76)"/>`,

    gear: id => {
      let d = "";
      for (let i = 0; i < 16; i++) {
        const a0 = i / 16 * Math.PI * 2, r = i % 2 ? 34 : 46, a1 = a0 + Math.PI * 2 / 16;
        const p = (rr, aa) => `${(100 + rr * Math.cos(aa)).toFixed(1)} ${(76 + rr * Math.sin(aa)).toFixed(1)}`;
        d += (i ? "L" : "M") + p(r, a0 + .06) + "L" + p(r, a1 - .06);
      }
      return `${ground(id, 56, 138)}${slab(id, d + "Z", 5, 7)}
        <circle cx="100" cy="76" r="16" fill="${AG(id)}"/><circle cx="100" cy="76" r="7" ${sa(HL, .9)}/>
        <circle cx="100" cy="76" r="26" ${ss(A, 1.5, .35)}/>`;
    },

    book: id => `${ground(id, 70, 134)}
      <path d="M100 56 C84 46 62 46 42 52 V120 C62 114 84 114 100 124 C116 114 138 114 158 120 V52 C138 46 116 46 100 56Z" transform="translate(0 6)" fill="${AG(id)}"/>
      <path d="M100 52 C84 42 62 42 44 48 V114 C62 108 84 108 100 118Z" fill="${F(id)}" stroke="${HL}" stroke-width="1.2"/>
      <path d="M100 52 C116 42 138 42 156 48 V114 C138 108 116 108 100 118Z" fill="${F2(id)}" stroke="${HL}" stroke-width="1.2"/>
      ${[0, 1, 2, 3].map(i => `<path d="M54 ${62 + i * 11} C66 ${58 + i * 11} 80 ${58 + i * 11} 90 ${63 + i * 11}" ${ss(I, 2, .18)}/><path d="M110 ${63 + i * 11} C120 ${58 + i * 11} 134 ${58 + i * 11} 146 ${62 + i * 11}" ${ss(I, 2, .18)}/>`).join("")}
      <path d="M128 44 v30 l7 -6 l7 6 v-30" ${sa(A)}/>`,

    bolt: id => `${ground(id, 46, 140)}
      ${slab(id, "M112 20 L64 84 H96 L86 134 L138 64 H104 Z", 7, 4)}
      <path d="M108 28 L74 76" ${ss(HL, 3, .8)}/>`,

    cloud: id => `${ground(id, 70, 134)}
      ${slab(id, "M62 112 a24 24 0 0 1 -2 -48 a32 32 0 0 1 60 -12 a26 26 0 0 1 38 22 a19 19 0 0 1 -4 38 Z", 6, 7)}
      <path d="M100 100 v-30 M88 82 l12 -12 l12 12" ${ss(A, 5)}/>
      <path d="M72 66 a20 20 0 0 1 22 -12" ${ss(HL, 3, .8)}/>`,

    graph: id => `${ground(id, 74, 140)}
      ${iso(id, 100, 104, 66, 34, 6, F(id), .6)}
      ${[[64, 104, 20], [88, 104, 34], [112, 104, 50], [136, 104, 70]].map(([x, y, h], i) =>
        `<path d="M${x - 10} ${y - h} L${x} ${y - h + 5} L${x} ${y + 5} L${x - 10} ${y}Z" ${sa(A, i === 3 ? .7 : .45)}/>
         <path d="M${x + 10} ${y - h} L${x} ${y - h + 5} L${x} ${y + 5} L${x + 10} ${y}Z" ${sa(A, i === 3 ? .95 : .65)}/>
         <path d="M${x} ${y - h - 5} L${x + 10} ${y - h} L${x} ${y - h + 5} L${x - 10} ${y - h}Z" fill="${i === 3 ? AG(id) : F(id)}" stroke="${HL}" stroke-width=".8"/>`).join("")}
      <path d="M58 72 C84 66 104 52 134 26" ${ss(A, 2, .6)} stroke-dasharray="3 5"/><circle cx="136" cy="24" r="4" ${sa(A)}/>`,

    nodes: id => {
      const P = [[100, 74, 20], [52, 50, 9], [150, 46, 10], [46, 104, 10], [156, 104, 9], [100, 26, 7], [104, 124, 8]];
      const E = [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [1, 5], [2, 5], [3, 6], [4, 6], [1, 3], [2, 4]];
      return `${ground(id, 60, 140)}
        ${E.map(([a, b]) => `<path d="M${P[a][0]} ${P[a][1]} L${P[b][0]} ${P[b][1]}" ${ss(A, 1.6, .45)}/>`).join("")}
        ${P.map(([x, y, r], i) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${i ? AG(id) : O(id)}"/>${i ? `<circle cx="${x - r * .3}" cy="${y - r * .3}" r="${r * .3}" ${sa(HL, .7)}/>` : ""}`).join("")}
        <ellipse cx="93" cy="66" rx="7" ry="4" ${sa(HL, .7)} transform="rotate(-25 93 66)"/>`;
    },

    cube: id => `${ground(id, 60, 140)}
      ${iso(id, 100, 82, 44, 24, 40, F(id))}
      <path d="M100 58 L144 82 L100 106 L56 82Z" ${sa(A, .15)}/>
      ${iso(id, 104, 30, 18, 10, 16, AG(id))}
      <path d="M104 44 v14" ${ss(A, 1.5, .5)} stroke-dasharray="2 4"/>`,
  };

  function obj(kind) {
    const id = "ca" + (uid++), draw = OBJ[kind] || OBJ.orb;
    return `<svg class="obj" viewBox="0 0 200 160" aria-hidden="true" focusable="false">${defs(id)}${draw(id)}</svg>`;
  }

  /* 等高线纹理：一组扭曲的同心环，圆心落在右侧，按 seed 变形 */
  function tex(seed) {
    let s = (seed >>> 0) || 1;
    const r = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
    const cx = 250 + r() * 90, cy = 40 + r() * 120;
    const k1 = 2 + Math.floor(r() * 3), k2 = 4 + Math.floor(r() * 3), p1 = r() * 6.28, p2 = r() * 6.28;
    let d = "";
    for (let i = 0; i < 18; i++) {
      const r0 = 14 + i * 13, a1 = 3 + i * .9, a2 = 1.5 + i * .5;
      for (let j = 0; j <= 72; j++) {
        const t = j / 72 * Math.PI * 2, rr = r0 + a1 * Math.sin(k1 * t + p1 + i * .15) + a2 * Math.sin(k2 * t + p2 - i * .1);
        d += (j ? "L" : "M") + (cx + rr * Math.cos(t) * 1.25).toFixed(1) + " " + (cy + rr * Math.sin(t)).toFixed(1);
      }
      d += "Z";
    }
    return `<svg class="tx" viewBox="0 0 380 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><path d="${d}" fill="none" style="stroke:${I}" stroke-opacity=".1" stroke-width=".7"/></svg>`;
  }

  window.CoverArt = { obj, tex, kinds: Object.keys(OBJ) };
})();
