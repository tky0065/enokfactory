// Module cartoon d'itfun-video : personnages stickman « tête ronde » en SVG, décors, accessoires.
// Chargé par render.js avant le moteur ; expose window.CT. Tout est déterministe en fonction de t.
(() => {
const INK = "#1d1d1f";
const S = (d, a = "") => `<path d="${d}" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
const F = (d, fill, a = "") => `<path d="${d}" fill="${fill}" stroke="${INK}" stroke-width="5" stroke-linejoin="round" ${a}/>`;
const dot = (x, y, rx = 7, ry = 10) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${INK}"/>`;

// ---------- visages (tête centrée en 100,95, rayon 78) ----------
const FACES = {
  neutral: dot(75, 92) + dot(125, 92) + S("M88 130 L112 130"),
  smug: S("M62 90 L88 90") + S("M112 90 L138 90") + `<path d="M64 91 A11 9 0 0 0 86 91Z M114 91 A11 9 0 0 0 136 91Z" fill="${INK}"/>` + S("M84 128 Q104 138 120 121"),
  happy: S("M63 96 Q75 80 87 96") + S("M113 96 Q125 80 137 96") + F("M78 120 Q100 152 122 120 Z", INK),
  angry: S("M58 70 L90 84") + S("M142 70 L110 84") + dot(76, 97, 6, 7) + dot(124, 97, 6, 7) +
    `<rect x="74" y="116" width="52" height="24" rx="7" fill="#fff" stroke="${INK}" stroke-width="5"/>` + S("M74 128 H126", 'stroke-width="3"') + S("M87 116 V140 M100 116 V140 M113 116 V140", 'stroke-width="3"'),
  shocked: `<circle cx="75" cy="90" r="16" fill="#fff" stroke="${INK}" stroke-width="5"/><circle cx="125" cy="90" r="16" fill="#fff" stroke="${INK}" stroke-width="5"/>` +
    `<circle cx="75" cy="92" r="6" fill="${INK}"/><circle cx="125" cy="92" r="6" fill="${INK}"/>` + S("M60 62 Q75 52 90 62") + S("M110 62 Q125 52 140 62") +
    `<ellipse cx="100" cy="136" rx="12" ry="16" fill="${INK}"/>`,
  worried: S("M62 76 L88 67") + S("M138 76 L112 67") + dot(76, 94) + dot(124, 94) + S("M82 134 Q91 126 100 133 Q109 140 118 132") +
    F("M154 46 Q166 66 154 74 Q142 66 154 46Z", "#7cc8ff"),
  sad: S("M62 74 L88 66") + S("M138 74 L112 66") + dot(76, 94) + dot(124, 94) + S("M82 138 Q100 122 118 138") + F("M70 106 Q76 118 70 124 Q64 118 70 106Z", "#7cc8ff"),
  cool: F("M54 80 H146 V94 Q142 110 122 109 Q105 108 104 92 H96 Q95 108 78 109 Q58 110 54 94Z", "#111") + S("M84 130 Q104 138 120 124"),
  think: S("M62 70 Q75 60 88 70") + S("M112 76 L138 76") + dot(80, 86, 6, 8) + dot(130, 86, 6, 8) + S("M92 132 Q104 128 116 134"),
  lol: S("M62 84 L84 94 L62 104") + S("M138 84 L116 94 L138 104") + F("M74 118 Q100 162 126 118 Z", INK) + F("M88 138 Q100 150 112 138 Z", "#ff7b8a", 'stroke-width="0"'),
  sleep: S("M62 94 Q75 102 88 94") + S("M112 94 Q125 102 138 94") + `<ellipse cx="100" cy="132" rx="7" ry="5" fill="${INK}"/>`,
};
const HEADFILL = { angry: "#9b6bd6" };

// ---------- chapeaux et coiffures ----------
const darker = c => c; // couleur fournie déjà assortie
const HATS = {
  none: () => "",
  cap: (c = "#5b7fa6") => F("M24 72 Q26 2 100 2 Q174 2 176 72 Z", c) + S("M60 10 Q54 40 52 70 M100 2 V70 M140 10 Q146 40 148 70", 'stroke-width="3" opacity=".45"') +
    `<ellipse cx="100" cy="74" rx="84" ry="13" fill="${c}" stroke="${INK}" stroke-width="5"/>`,
  bowler: c => F("M38 64 Q36 -8 100 -8 Q164 -8 162 64 Z", c || "#2a2a2e") + `<rect x="38" y="46" width="124" height="14" fill="#5b4636"/>` +
    `<ellipse cx="100" cy="64" rx="86" ry="13" fill="${c || "#2a2a2e"}" stroke="${INK}" stroke-width="5"/>`,
  top: c => F("M52 62 V-70 H148 V62 Z", c || "#2a2a2e") + `<rect x="52" y="34" width="96" height="16" fill="#b3263a"/>` +
    `<ellipse cx="100" cy="62" rx="82" ry="12" fill="${c || "#2a2a2e"}" stroke="${INK}" stroke-width="5"/>`,
  hard: c => F("M24 68 Q28 -4 100 -4 Q172 -4 176 68 Z", c || "#ffcb21") + S("M100 -4 V60", 'stroke-width="4"') +
    `<ellipse cx="100" cy="68" rx="92" ry="12" fill="${c || "#ffcb21"}" stroke="${INK}" stroke-width="5"/>`,
  beanie: (c = "#e0453a") => F("M26 62 Q32 -2 100 -2 Q168 -2 174 62 Z", c) + `<rect x="22" y="44" width="156" height="26" rx="12" fill="${c}" stroke="${INK}" stroke-width="5"/>` +
    `<circle cx="100" cy="-10" r="15" fill="#fff" stroke="${INK}" stroke-width="5"/>`,
  hair: c => F("M22 92 Q14 6 100 8 Q186 6 178 92 Q170 46 132 40 Q118 58 82 50 Q44 50 22 92Z", c || "#7a4a26"),
  messy: c => F("M22 90 L18 40 L40 50 L46 8 L70 30 L86 -2 L104 26 L128 -4 L136 28 L164 10 L160 44 L184 40 L178 90 Q166 50 100 46 Q34 50 22 90Z", c || "#3a2a20"),
  headset: () => S("M20 100 Q18 4 100 4 Q182 4 180 100", 'stroke-width="11"') + `<rect x="10" y="80" width="24" height="44" rx="10" fill="#333"/><rect x="166" y="80" width="24" height="44" rx="10" fill="#333"/>` +
    S("M178 118 Q176 150 128 140", 'stroke-width="5"') + `<circle cx="124" cy="140" r="7" fill="#333"/>`,
};
const HOOD = c => `<circle cx="100" cy="100" r="96" fill="${c}" stroke="${INK}" stroke-width="5"/>`;

// ---------- bras ----------
const hand = (x, y) => `<circle cx="${x}" cy="${y}" r="9" fill="#fbfbf7" stroke="${INK}" stroke-width="4"/>`;
const ARMS = {
  down: S("M62 200 Q44 240 46 282") + S("M138 200 Q156 240 154 282") + hand(46, 284) + hand(154, 284),
  up: S("M62 198 Q36 150 32 104") + S("M138 198 Q164 150 168 104") + hand(32, 100) + hand(168, 100),
  point: S("M62 200 Q44 240 46 282") + S("M138 202 Q172 198 200 186") + hand(46, 284) + hand(204, 185),
  hips: S("M62 200 Q28 232 64 258") + S("M138 200 Q172 232 136 258"),
  cross: S("M62 200 Q68 236 132 226") + S("M138 200 Q130 240 70 230") + hand(132, 226) + hand(70, 230),
  type: S("M62 200 Q58 248 88 254") + S("M138 200 Q142 248 112 254") + hand(88, 254) + hand(112, 254),
  wave: S("M62 200 Q44 240 46 282") + S("M138 198 Q170 160 176 112") + hand(46, 284) + hand(178, 108),
  facepalm: S("M62 200 Q44 240 46 282") + S("M138 200 Q160 170 118 118") + hand(46, 284) + `<ellipse cx="112" cy="112" rx="18" ry="14" fill="#fbfbf7" stroke="${INK}" stroke-width="4"/>`,
};

// ---------- personnage ----------
// c = {hat, hat_color, coat, tie, skin, face, arms, glasses, hood, states:[{at, face, arms, shake}]}
function charSVG(c) {
  const coat = c.coat || "#3f7d6e", skin = c.skin || "#fbfbf7";
  const faces = new Set([c.face || "neutral", ...(c.states || []).map(s => s.face).filter(Boolean)]);
  const arms = new Set([c.arms || "down", ...(c.states || []).map(s => s.arms).filter(Boolean)]);
  const hat = HATS[c.hat || "none"] ? HATS[c.hat || "none"](c.hat_color) : "";
  let g = `<ellipse class="gshadow" cx="100" cy="410" rx="92" ry="17" fill="rgba(0,0,0,.24)"/>`;
  g += S("M84 292 L80 402", 'stroke-width="7"') + S("M116 292 L120 402", 'stroke-width="7"') +
    `<ellipse cx="72" cy="405" rx="15" ry="7" fill="${INK}"/><ellipse cx="128" cy="405" rx="15" ry="7" fill="${INK}"/>`;
  g += F("M56 232 Q52 160 100 160 Q148 160 144 232 L140 292 Q100 306 60 292Z", coat);
  g += `<path d="M118 166 Q146 176 144 232 L140 292 Q130 297 120 299 Q128 230 118 166Z" fill="rgba(0,0,0,.16)"/><path d="M66 180 Q60 200 62 240" stroke="rgba(255,255,255,.28)" stroke-width="9" fill="none" stroke-linecap="round"/>`;
  if (c.hoodie) g += S("M86 168 L82 214 M114 168 L118 214", 'stroke-width="3"') + F("M72 250 H128 V276 H72Z", "rgba(0,0,0,.12)", 'stroke-width="3"');
  else {
    g += F("M82 162 L100 200 L118 162 Z", "#fff");
    if (c.tie) g += F("M95 180 L105 180 L110 228 L100 242 L90 228Z", c.tie, 'stroke-width="4"');
    else g += `<circle cx="100" cy="222" r="4" fill="${INK}"/><circle cx="100" cy="248" r="4" fill="${INK}"/>`;
  }
  for (const a of arms) g += `<g data-arms="${a}">${ARMS[a] || ARMS.down}</g>`;
  if (c.hood) g += HOOD(c.hood === true ? coat : c.hood);
  g += `<circle class="head" cx="100" cy="95" r="78" fill="${skin}" stroke="${INK}" stroke-width="5"/>`;
  g += `<path d="M160 60 A72 72 0 0 1 64 160 A80 80 0 0 0 160 60Z" fill="rgba(0,0,0,.09)"/><ellipse cx="66" cy="52" rx="20" ry="11" fill="#fff" opacity=".7" transform="rotate(-35 66 52)"/>`;
  for (const f of faces) g += `<g data-face="${f}">${FACES[f] || FACES.neutral}</g>`;
  if (c.glasses) g += `<g fill="rgba(255,255,255,.25)" stroke="${INK}" stroke-width="4"><circle cx="75" cy="92" r="19"/><circle cx="125" cy="92" r="19"/></g>` + S("M94 90 Q100 84 106 90", 'stroke-width="4"');
  g += hat;
  g += `<g class="steam" opacity="0">${F("M18 10 Q6 -6 22 -14 Q30 -30 46 -20 Q62 -26 64 -8 Q76 2 60 12 Q44 22 30 16 Q16 22 18 10Z", "#fff", 'stroke-width="4"')}` +
    `${F("M136 -8 Q130 -24 146 -28 Q158 -40 172 -28 Q188 -28 184 -10 Q192 4 176 8 Q160 18 148 8 Q132 10 136 -8Z", "#fff", 'stroke-width="4"')}</g>`;
  g += `<g class="zzz" opacity="0" font-family="Inter Display" font-weight="900" fill="${INK}"><text x="160" y="10" font-size="40">z</text><text x="186" y="-30" font-size="52">Z</text></g>`;
  const tr = c.flip ? ' transform="matrix(-1 0 0 1 200 0)"' : "";
  return `<svg class="chr" viewBox="-40 -90 280 510" width="${(c.h || 760) * 280 / 510}" height="${c.h || 760}" overflow="visible"><g class="rig"><g${tr}>${g}</g></g></svg>`;
}
const cl = x => Math.max(0, Math.min(1, x)), eo = x => 1 - Math.pow(1 - x, 3), eb = x => { const a = 1.70158; return 1 + (a + 1) * Math.pow(x - 1, 3) + a * Math.pow(x - 1, 2); };

// anime un personnage : node = conteneur, c = config, t = temps, t0 = apparition, st = [{t, face, arms, shake, anim}]
function charUpdate(node, c, t, t0, st) {
  let cur = { face: c.face || "neutral", arms: c.arms || "down", shake: false, anim: c.anim || "bob" };
  let since = t0;
  for (const s of st) if (t >= s.t) { cur = { ...cur, ...s.v }; since = s.t; }
  node.querySelectorAll("[data-face]").forEach(e => e.style.display = e.dataset.face === cur.face ? "" : "none");
  node.querySelectorAll("[data-arms]").forEach(e => e.style.display = e.dataset.arms === cur.arms ? "" : "none");
  const head = node.querySelector(".head"); head.setAttribute("fill", HEADFILL[cur.face] || c.skin || "#fbfbf7");
  const steam = node.querySelector(".steam"), lt = t - t0;
  steam.setAttribute("opacity", cur.face === "angry" ? (0.75 + 0.25 * Math.sin(t * 9)).toFixed(2) : 0);
  if (cur.face === "angry") steam.setAttribute("transform", `translate(0 ${-((t * 40) % 24)}) `);
  node.querySelector(".zzz").setAttribute("opacity", cur.face === "sleep" ? 0.6 + 0.4 * Math.sin(t * 3) : 0);
  let x = 0, y = 0, r = 0, sx = 1, sy = 1, op = lt < 0 ? 0 : 1;
  const ph = (c.x || 0) * 0.013;
  // entrée
  const en = c.enter || "none", q = cl(lt / 0.55);
  if (en === "left" || en === "right") { const d = en === "left" ? -900 : 900; x += d * (1 - eo(q)); y -= Math.abs(Math.sin(lt * 14)) * 22 * (1 - q); }
  if (en === "drop") { y -= 1400 * (1 - eo(q)); if (q >= 1 && lt < 0.75) { const k = cl((lt - 0.55) / 0.2); sy = 1 - 0.12 * Math.sin(k * Math.PI); sx = 1 + 0.08 * Math.sin(k * Math.PI); } }
  if (en === "pop") { const k = eb(cl(lt / 0.4)); sx = sy = lt < 0 ? 0.01 : Math.max(0.01, k); }
  // déplacement
  if (c.move) { const m = st.mv; const p = eo(cl((t - m.t) / m.dur)); x += (m.to - (c.x || 0)) * p; if (t > m.t && t < m.t + m.dur) y -= Math.abs(Math.sin((t - m.t) * 12)) * 18; }
  // attitude
  if (cur.anim === "bob") { y -= Math.abs(Math.sin(t * 2.6 + ph)) * 7; sy *= 1 + Math.sin(t * 5.2 + ph) * 0.008; }
  if (cur.anim === "hop") { y -= Math.abs(Math.sin(t * 7 + ph)) * 60; }
  if (cur.anim === "talk") { y -= Math.abs(Math.sin(t * 9 + ph)) * 6; r = Math.sin(t * 4.5 + ph) * 1.6; }
  if (cur.anim === "tremble") { x += Math.sin(t * 60) * 4; }
  if (cur.shake) { const k = cl(1 - (t - since) / 0.7); x += Math.sin(t * 55) * 16 * Math.max(k, 0.25); r += Math.sin(t * 41) * 2; }
  node.style.opacity = op;
  node.style.transform = `translate(${x}px,${y}px) rotate(${r}deg) scale(${sx},${sy})`;
}

// ---------- décors (1080 x 1920) ----------
// chaque décor reçoit ses propres identifiants de dégradés : sinon le premier décor (masqué) les capte tous
let setN = 0;
const VIG = `<radialGradient id="vig" cx="50%" cy="46%" r="72%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".42"/></radialGradient>`;
const wrap = (inner, defs = "", vig = true) => { const k = "g" + (++setN) + "_";
  return `<svg class="set" viewBox="0 0 1080 1920" width="1080" height="1920" preserveAspectRatio="none"><defs>${defs}${VIG}</defs>${inner}${vig ? '<rect width="1080" height="1920" fill="url(#vig)"/>' : ""}</svg>`
    .replace(/id="(\w+)"/g, `id="${k}$1"`).replace(/url\(#(\w+)\)/g, `url(#${k}$1)`); };
const lg = (id, a, b, x2 = 0, y2 = 1) => `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
const cloud = (x, y, s = 1, o = 1) => `<g transform="translate(${x} ${y}) scale(${s})" fill="#fff" opacity="${o}"><ellipse cx="0" cy="0" rx="90" ry="40"/><ellipse cx="60" cy="-25" rx="70" ry="50"/><ellipse cx="130" cy="0" rx="80" ry="38"/></g>`;
function planks(y0, color, n = 18) { let s = ""; for (let i = 0; i <= n; i++) { const t = i / n; s += `<line x1="${540 + (t - .5) * 900}" y1="${y0}" x2="${540 + (t - .5) * 4200}" y2="1920" stroke="${color}" stroke-width="4"/>`; } return s; }
function skyline(y, color, seed = 1, lit = false) {
  let s = "", x = -20, k = seed;
  const rnd = () => (k = (k * 9301 + 49297) % 233280) / 233280;
  while (x < 1100) { const w = 60 + rnd() * 90, h = 80 + rnd() * 260; s += `<rect x="${x}" y="${y - h}" width="${w}" height="${h + 400}" fill="${color}"/>`;
    if (lit) for (let yy = y - h + 18; yy < y - 10; yy += 34) for (let xx = x + 12; xx < x + w - 14; xx += 26) if (rnd() > .45) s += `<rect x="${xx}" y="${yy}" width="12" height="16" fill="#ffd66b" opacity=".85"/>`;
    x += w + 6; }
  return s;
}
function monitor(x, y, w = 300, glow = false) {
  const h = w * 0.62; let code = "";
  const cols = ["#7ee787", "#79c0ff", "#ffa657", "#d2a8ff", "#ff7b72"];
  for (let i = 0; i < 7; i++) code += `<rect x="${x + 24 + (i % 3) * 18}" y="${y + 24 + i * (h - 40) / 7}" width="${w * (0.25 + ((i * 37) % 50) / 100)}" height="${(h - 40) / 14}" rx="4" fill="${cols[i % 5]}" opacity=".9"/>`;
  return (glow ? `<ellipse cx="${x + w / 2}" cy="${y + h / 2}" rx="${w * 1.2}" ry="${h * 1.4}" fill="#5ab0ff" opacity=".12"/>` : "") +
    `<rect x="${x + w / 2 - 14}" y="${y + h}" width="28" height="50" fill="#333"/><rect x="${x + w / 2 - 70}" y="${y + h + 44}" width="140" height="14" rx="6" fill="#333"/>` +
    `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="#222" stroke="${INK}" stroke-width="6"/><rect x="${x + 12}" y="${y + 12}" width="${w - 24}" height="${h - 24}" rx="6" fill="#0f1e33"/>` + code;
}
function rack(x, y, w, h, alarm, seed) {
  let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="#1e293b" stroke="#0b1220" stroke-width="8"/>`; let k = seed;
  for (let yy = y + 24; yy < y + h - 40; yy += 56) { s += `<rect x="${x + 16}" y="${yy}" width="${w - 32}" height="42" rx="5" fill="#2b3a52"/>`;
    for (let i = 0; i < 3; i++) { k = (k * 7 + 3) % 11; const c = alarm && k % 3 === 0 ? "#ff3b4e" : k % 4 === 0 ? "#4da3ff" : "#3dff8f"; s += `<circle class="led" cx="${x + 34 + i * 20}" cy="${yy + 21}" r="6" fill="${c}"/>`; }
    s += `<rect x="${x + w - 90}" y="${yy + 14}" width="60" height="14" rx="4" fill="#16202f"/>`; }
  return s;
}

// ---------- décors en perspective ----------
const rnd = seed => { let k = seed; return () => (k = (k * 9301 + 49297) % 233280) / 233280; };
const P = pts => pts.map(p => p.map(v => v.toFixed(1)).join(",")).join(" ");
// façade fuyante : bord proche (xn, tn..bn) vers bord lointain (xf, tf..bf)
function facade(xn, tn, bn, xf, tf, bf, fill, win, cols = 5, rows = 8, seed = 1) {
  const at = (u, v) => [xn + (xf - xn) * u, (tn + (tf - tn) * u) + ((bn + (bf - bn) * u) - (tn + (tf - tn) * u)) * v];
  let s = `<polygon points="${P([at(0, 0), at(1, 0), at(1, 1), at(0, 1)])}" fill="${fill}" stroke="${INK}" stroke-width="6"/>`; const r = rnd(seed);
  for (let c = 0; c < cols; c++) for (let w = 0; w < rows; w++) {
    const u1 = (c + .2) / cols, u2 = (c + .75) / cols, v1 = (w + .2) / rows, v2 = (w + .7) / rows;
    s += `<polygon points="${P([at(u1, v1), at(u2, v1), at(u2, v2), at(u1, v2)])}" fill="${win && r() > .5 ? "#ffd66b" : "#2c3e57"}" opacity=".9"/>`;
  }
  return s;
}
function rays(vx, vy, y0, n, spread, color, w = 5) { let s = ""; for (let i = 0; i <= n; i++) { const t = i / n - .5; s += `<line x1="${vx + t * spread * .18}" y1="${y0}" x2="${vx + t * spread}" y2="1920" stroke="${color}" stroke-width="${w}"/>`; } return s; }
function depthLines(y0, n, color) { let s = ""; for (let i = 1; i <= n; i++) { const y = y0 + (1920 - y0) * Math.pow(i / n, 2); s += `<line x1="0" y1="${y}" x2="1080" y2="${y}" stroke="${color}" stroke-width="${2 + i}"/>`; } return s; }
function crowd(y0, y1, rows, seed) { const r = rnd(seed), cols = ["#ff5a5a", "#ffd23f", "#4da3ff", "#3dc47e", "#ff9f40", "#b07cff", "#fff"]; let s = "";
  for (let k = 0; k < rows; k++) { const y = y0 + (y1 - y0) * k / (rows - 1), rad = 9 + k * 2.2;
    s += `<rect x="0" y="${y - rad * .2}" width="1080" height="${rad * 1.6}" fill="rgba(0,0,0,.18)"/>`;
    for (let x = rad; x < 1080; x += rad * 2.3) { const xx = x + (r() - .5) * rad, c = cols[Math.floor(r() * cols.length)];
      s += `<circle cx="${xx}" cy="${y - (r() > .8 ? rad * .6 : 0)}" r="${rad}" fill="${c}"/><rect x="${xx - rad}" y="${y + rad * .6}" width="${rad * 2}" height="${rad * 1.4}" rx="${rad * .5}" fill="${c}" opacity=".7"/>`; } }
  return s; }
function spot(x, top, spread, op = .09) { return `<polygon points="${x - 30},${top} ${x + 30},${top} ${x + spread},1700 ${x - spread},1700" fill="#fff" opacity="${op}"/>`; }
const SETS = {
  bureau: o => wrap(
    `<rect width="1080" height="1240" fill="url(#w)"/>` +
    `<rect x="120" y="250" width="840" height="800" rx="10" fill="#7a5237"/><rect x="150" y="280" width="780" height="740" fill="url(#s)"/>` +
    cloud(230, 400, 1.1) + cloud(640, 330, .9) + `<g opacity=".9">${skyline(1020, "#9fb7cc", 3)}</g>` + `<rect x="0" y="1020" width="1080" height="260" fill="url(#w)"/>` +
    `<rect x="120" y="1020" width="840" height="34" fill="#6a4630"/><rect x="530" y="280" width="20" height="740" fill="#7a5237"/><rect x="150" y="640" width="780" height="20" fill="#7a5237"/>` +
    `<rect y="1222" width="1080" height="28" fill="#8b5e3c"/><rect y="1248" width="1080" height="672" fill="url(#f)"/>` + planks(1248, "rgba(0,0,0,.12)") +
    `<polygon points="600,1186 1080,1186 1080,1222 590,1222" fill="#9c6b45" stroke="${INK}" stroke-width="6"/><rect x="640" y="1222" width="22" height="210" fill="#6d4a30"/>` + monitor(700, 960, 300) +
    `<polygon points="70,1230 190,1230 172,1360 88,1360" fill="#c4633f" stroke="${INK}" stroke-width="6"/><g fill="#4caf50" stroke="${INK}" stroke-width="5"><ellipse cx="100" cy="1170" rx="34" ry="70" transform="rotate(-25 100 1170)"/><ellipse cx="160" cy="1160" rx="34" ry="76" transform="rotate(22 160 1160)"/><ellipse cx="130" cy="1140" rx="30" ry="86"/></g>`,
    lg("w", "#f6e3c4", "#e8c597") + lg("s", "#6fbdf2", "#d4efff") + lg("f", "#c98d55", "#9c6136")),
  nuit: o => wrap(
    `<rect width="1080" height="1240" fill="url(#w)"/>` +
    `<rect x="120" y="250" width="840" height="800" rx="10" fill="#3a2f44"/><rect x="150" y="280" width="780" height="740" fill="url(#s)"/>` +
    `<circle cx="760" cy="400" r="60" fill="#fff4c9"/><circle cx="785" cy="385" r="56" fill="#1b2350"/>` +
    [...Array(30)].map((_, i) => `<circle cx="${170 + (i * 263) % 740}" cy="${300 + (i * 151) % 420}" r="${2 + i % 3}" fill="#fff" opacity=".8"/>`).join("") +
    skyline(1020, "#141a3a", 5, true) + `<rect x="0" y="1020" width="1080" height="260" fill="url(#w)"/>` +
    `<rect x="120" y="1020" width="840" height="34" fill="#2a2233"/><rect x="530" y="280" width="20" height="740" fill="#3a2f44"/><rect x="150" y="640" width="780" height="20" fill="#3a2f44"/>` +
    `<rect y="1222" width="1080" height="28" fill="#2a2233"/><rect y="1248" width="1080" height="672" fill="url(#f)"/>` + planks(1248, "rgba(0,0,0,.25)") +
    `<polygon points="600,1186 1080,1186 1080,1222 590,1222" fill="#4a3a4e" stroke="${INK}" stroke-width="6"/><rect x="640" y="1222" width="22" height="210" fill="#2e2433"/>` + monitor(700, 960, 300, true),
    lg("w", "#262c55", "#1c2040") + lg("s", "#0b1030", "#1b2350") + lg("f", "#3b3046", "#241c2c")),
  serveurs: o => wrap(
    `<rect width="1080" height="1260" fill="url(#w)"/>` + [0, 1, 2].map(i => `<rect x="${80 + i * 340}" y="110" width="240" height="22" rx="8" fill="#cfe6ff" opacity=".85"/>`).join("") +
    [0, 1, 2, 3, 4].map(i => rack(40 + i * 205, 360, 180, 880, o.alarm, i * 3 + 1)).join("") +
    `<rect y="1240" width="1080" height="680" fill="url(#f)"/>` + planks(1240, "rgba(30,40,60,.18)", 10) +
    [0, 1, 2, 3, 4, 5].map(i => `<line x1="0" y1="${1240 + i * i * 22}" x2="1080" y2="${1240 + i * i * 22}" stroke="rgba(30,40,60,.18)" stroke-width="4"/>`).join(""),
    lg("w", "#0e1b2f", "#18294a") + lg("f", "#cdd7e3", "#94a6bd")),
  dehors: o => wrap(
    `<rect width="1080" height="1300" fill="url(#s)"/><circle cx="860" cy="260" r="80" fill="#fff3b0"/>` + cloud(120, 300, 1.2) + cloud(600, 480, .9) + cloud(300, 650, .7, .85) +
    `<g opacity=".7">${skyline(1150, "#9cc1dc", 7)}</g>` +
    `<rect x="160" y="760" width="760" height="460" fill="#eef2f6" stroke="${INK}" stroke-width="7"/><rect x="140" y="730" width="800" height="40" fill="#c6d2de" stroke="${INK}" stroke-width="7"/>` +
    [0, 1, 2, 3].map(i => `<rect x="200" y="${800 + i * 70}" width="680" height="34" fill="#9fb4c8" opacity=".8"/>`).join("") +
    `<rect x="470" y="1080" width="140" height="140" fill="#5a6b7c" stroke="${INK}" stroke-width="6"/>` +
    `<rect y="1210" width="1080" height="160" fill="#7cc36a"/><rect y="1360" width="1080" height="560" fill="url(#r)"/>` + planks(1360, "rgba(255,255,255,.25)", 6),
    lg("s", "#5fb6ef", "#d6f0ff") + lg("r", "#c9c3b8", "#a59d90")),
  reunion: o => wrap(
    `<rect width="1080" height="1260" fill="url(#w)"/><rect x="140" y="300" width="800" height="560" rx="12" fill="#fff" stroke="#8d99a6" stroke-width="16"/>` +
    [0, 1, 2, 3].map(i => `<rect x="${260 + i * 150}" y="${760 - (i + 1) * 90}" width="90" height="${(i + 1) * 90}" fill="${["#4da3ff", "#3dc47e", "#ffb020", "#ff5a5a"][i]}" opacity=".85"/>`).join("") +
    S("M230 720 Q480 640 820 420", 'stroke="#e0362c" stroke-width="9"') + F("M820 420 L782 424 L806 452Z", "#e0362c", 'stroke="#e0362c"') +
    `<rect y="1250" width="1080" height="670" fill="url(#f)"/><polygon points="-40,1700 1120,1700 1120,1920 -40,1920" fill="#7b5537" stroke="${INK}" stroke-width="8"/>`,
    lg("w", "#dfe9f2", "#c6d4e2") + lg("f", "#8e9fb5", "#6b7d96")),
  stade: o => wrap(
    `<rect width="1080" height="1100" fill="url(#s)"/>` + cloud(140, 210, .9, .8) + cloud(700, 150, .7, .7) +
    [70, 1010].map(x => `<rect x="${x - 10}" y="160" width="20" height="560" fill="#3b4252"/><rect x="${x - 70}" y="110" width="140" height="70" rx="8" fill="#e8eef5" stroke="${INK}" stroke-width="6"/><ellipse cx="${x}" cy="150" rx="170" ry="110" fill="#fffbe0" opacity=".28"/>`).join("") +
    `<polygon points="0,520 1080,520 1080,1080 0,1080" fill="#3d4658"/><polygon points="-20,500 1100,500 1080,540 0,540" fill="#2a3142" stroke="${INK}" stroke-width="6"/>` + `<g opacity=".55">${crowd(580, 1030, 8, 11)}</g><rect x="0" y="540" width="1080" height="520" fill="#1d2433" opacity=".35"/>` +
    [0, 1, 2, 3, 4, 5].map(i => `<rect x="${i * 180}" y="1060" width="180" height="70" fill="${[o.color || "#ff2d20", "#ffffff", o.color2 || "#00add8"][i % 3]}" stroke="${INK}" stroke-width="5"/>`).join("") +
    `<polygon points="0,1130 1080,1130 1080,1920 0,1920" fill="url(#t)"/>` + rays(540, 900, 1130, 8, 2600, "rgba(255,255,255,.85)", 6) + depthLines(1130, 7, "rgba(255,255,255,.18)") +
    `<polygon points="0,1130 1080,1130 1080,1150 0,1150" fill="rgba(0,0,0,.25)"/>`,
    lg("s", "#2d6cdf", "#a8d8ff") + lg("t", "#d0563b", "#9c3424")),
  plateau: o => wrap(
    `<rect width="1080" height="1300" fill="url(#w)"/>` + [...Array(14)].map((_, i) => `<rect x="${i * 80}" y="0" width="40" height="1300" fill="rgba(255,255,255,.025)"/>`).join("") +
    `<ellipse cx="540" cy="520" rx="520" ry="360" fill="${o.color || "#3d7bff"}" opacity=".22"/>` +
    `<rect x="160" y="250" width="760" height="500" rx="24" fill="url(#sc)" stroke="${INK}" stroke-width="10"/><rect x="190" y="280" width="700" height="440" rx="12" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="4"/>` +
    [...Array(9)].map((_, i) => `<circle cx="${140 + i * 100}" cy="860" r="9" fill="${i % 2 ? (o.color || "#3d7bff") : "#ffcf5a"}"/>`).join("") +
    spot(180, -10, 360) + spot(900, -10, 360) + spot(540, -10, 280, .07) +
    `<rect y="1280" width="1080" height="640" fill="url(#f)"/>` + rays(540, 1000, 1280, 12, 3400, "rgba(120,170,255,.18)", 3) + depthLines(1280, 8, "rgba(120,170,255,.14)") +
    `<rect x="160" y="1290" width="760" height="220" rx="24" fill="url(#sc)" opacity=".18"/>` +
    `<ellipse cx="540" cy="1560" rx="420" ry="90" fill="#fff" opacity=".07"/>`,
    lg("w", "#0b1430", "#1b2d63") + lg("sc", o.color || "#3d7bff", o.color2 || "#ff3d81", 1, 1) + lg("f", "#1d2b5c", "#070d22")),
  rue: o => wrap(
    `<rect width="1080" height="1000" fill="url(#s)"/>` + cloud(380, 230, .8, .9) + (o.night ? [...Array(30)].map((_, i) => `<circle cx="${(i * 263) % 1080}" cy="${60 + (i * 151) % 600}" r="${2 + i % 3}" fill="#fff" opacity=".8"/>`).join("") : "") +
    `<g opacity=".95">${skyline(980, o.night ? "#1c2350" : "#8fb0cc", 4, !!o.night)}</g>` +
    `<polygon points="-600,1920 1680,1920 600,980 480,980" fill="#4b4f58"/>` +
    `<polygon points="-600,1920 -150,1920 480,980 455,980" fill="#a7a29a"/><polygon points="1230,1920 1680,1920 625,980 600,980" fill="#a7a29a"/>` +
    [0, 1, 2, 3, 4, 5].map(i => { const a = Math.pow(i / 6, 1.7), b = Math.pow((i + .5) / 6, 1.7), y1 = 980 + 940 * a, y2 = 980 + 940 * b, w1 = 4 + 40 * a, w2 = 4 + 40 * b;
      return `<polygon points="${540 - w1},${y1} ${540 + w1},${y1} ${540 + w2},${y2} ${540 - w2},${y2}" fill="#f4f1e8"/>`; }).join("") +
    facade(0, 150, 1560, 440, 760, 990, o.night ? "#5a4a6a" : "#d9a679", !!o.night, 4, 9, 3) +
    facade(1080, 150, 1560, 640, 760, 990, o.night ? "#3f5470" : "#8fb3d1", !!o.night, 4, 9, 8),
    o.night ? lg("s", "#0b1030", "#2a2f6a") : lg("s", "#4aa6ef", "#cdeeff")),
  uni: o => wrap(`<rect width="1080" height="1920" fill="url(#u)"/><ellipse cx="540" cy="760" rx="620" ry="520" fill="#fff" opacity=".16"/>` + rays(540, 1100, 1350, 10, 3000, "rgba(255,255,255,.12)", 4) + depthLines(1350, 6, "rgba(255,255,255,.10)"), lg("u", o.color || "#ffcf5a", o.color2 || "#ff8a3d")),
};

// ---------- accessoires ----------
function paper(p) {
  return `<div class="paper"><div class="mast">${p.masthead || "Le Dev Quotidien"}</div><div class="dl"><span>${p.date || "ÉDITION SPÉCIALE"}</span><span>1 €</span></div>` +
    `<div class="hl">${p.html || p.text}</div><div class="cols"><div class="pic">${p.pic || ""}</div><div class="txt">${"<i></i>".repeat(9)}</div></div></div>`;
}
const MONTHS = ["JANVIER", "FÉVRIER", "MARS", "AVRIL", "MAI", "JUIN", "JUILLET", "AOÛT", "SEPTEMBRE", "OCTOBRE", "NOVEMBRE", "DÉCEMBRE"];
function calendar() { return `<div class="cal"><div class="mo"></div><div class="days">${[...Array(35)].map((_, i) => `<span>${i < 3 ? "" : i - 2 <= 31 ? i - 2 : ""}</span>`).join("")}</div></div>`; }
function gauge(g) { return `<div class="gauge"><div class="gl">${g.label || ""}</div><div class="tube"><div class="gf"></div></div><div class="gv"></div></div>`; }
function sign(s) { return `<div class="sign"><div class="board">${s.html || s.text}</div><div class="post"></div></div>`; }
function fire() { return `<svg class="fire" viewBox="0 0 200 260" width="${260}" height="${338}">` +
  `<path class="f1" d="M100 250 Q10 240 30 150 Q40 100 70 70 Q68 120 96 130 Q80 60 120 10 Q120 80 160 110 Q200 150 180 200 Q170 250 100 250Z" fill="#ff5a1f" stroke="${INK}" stroke-width="6"/>` +
  `<path class="f2" d="M100 248 Q50 244 58 190 Q64 160 84 140 Q86 176 104 180 Q100 140 128 110 Q130 160 148 180 Q160 210 146 232 Q132 250 100 248Z" fill="#ffc21f"/></svg>`; }

window.CT = { charSVG, charUpdate, SETS, paper, calendar, gauge, sign, fire, MONTHS };
})();
