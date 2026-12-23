(() => {
const cv = document.getElementById('plan'), cx = cv.getContext('2d');
const W = 900, H = 600, OY = 40;
const $ = id => document.getElementById(id);
const rand = (a, b) => a + Math.random() * (b - a);
const gauss = () => { let u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };

/* ---- the floor ---- */
const R = {
  door: { x: 18, y: 230, w: 82, h: 110, name: 'door' },
  pool: { x: 118, y: 50, w: 230, h: 460, name: 'room 1\nthe pool room' },
  tree: { x: 366, y: 30, w: 328, h: 500, name: 'room 2\nthe tree room' },
  shop: { x: 712, y: 480, w: 172, h: 50, name: 'the shop' },
  morn: { x: 712, y: 30, w: 172, h: 440, name: 'room 3A\nthe shadow of the dawn' }
};
const poolC = { x: 233, y: 280 }, treeC = { x: 530, y: 288 };
const lanternA = { x: 233, y: 150 }, lanternB = { x: 798, y: 104 };
/* the glass line: lantern one, over the tree, to the dawn lantern */
const LINE = [lanternA, { x: 233, y: 70 }, { x: 530, y: 70 }, treeC, { x: 703, y: 104 }, lanternB];
const segLen = LINE.slice(1).map((p, i) => Math.hypot(p.x - LINE[i].x, p.y - LINE[i].y));
const lineLen = segLen.reduce((a, b) => a + b, 0);
const along = d => { for (let i = 0; i < segLen.length; i++) { if (d <= segLen[i]) { const k = d / segLen[i]; return { x: LINE[i].x + (LINE[i + 1].x - LINE[i].x) * k, y: LINE[i].y + (LINE[i + 1].y - LINE[i].y) * k }; } d -= segLen[i]; } return lanternB; };
/* futons: 300 places in rings around the tree */
const FUT = [];
[[62, 28], [81, 38], [100, 46], [119, 54], [138, 62], [156, 72]].forEach(([r, n]) => {
  for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2 + r; FUT.push({ x: treeC.x + Math.cos(a) * r * .98, y: treeC.y + Math.sin(a) * r * 1.38, who: null }); }
});
const COUCH = [[132, 90, 40, 12], [296, 90, 40, 12], [132, 470, 40, 12], [296, 470, 40, 12], [126, 260, 12, 40], [328, 260, 12, 40]];
const DOORS = { poolIn: { x: 118, y: 285 }, treeIn: { x: 366, y: 285 }, mornIn: { x: 712, y: 220 } };

const spotPool = () => { const a = rand(0, Math.PI * 2), r = rand(62, 104); return { x: poolC.x + Math.cos(a) * r, y: poolC.y + Math.sin(a) * r * 1.9 }; };
const spotWake = () => ({ x: rand(724, 872), y: rand(124, 256) });
const spotBar = () => ({ x: rand(724, 872), y: rand(318, 430) });

/* ---- the night ---- */
/* four shows, tickets for 5, 6, 7 and 8; the tree half an hour after: load in for 20 minutes, dream for 25, walk out into the dawn */
const START = 17 * 60, CLOSE = 22.25 * 60, SHOWS = [17.5, 18.5, 19.5, 20.5].map(h => h * 60), LOAD = 20, DREAM = 25, OUT = 5, WAKE_AT = 50, WAKE = 10;
let PER = 250, G, t, plan, total, playing = true, speed = 1, pulses = [], flashA = 0, flashB = 0;
const reset = () => {
  G = []; t = START; total = 0; FUT.forEach(f => f.who = null);
  plan = [];
  SHOWS.forEach(S => { const seats = FUT.map((_, i) => i).sort(() => Math.random() - .5); for (let i = 0; i < PER; i++) plan.push({ at: S - 33 + 30 * Math.random(), S, seat: seats[i] }); });
  plan.sort((a, b) => a.at - b.at);
};
reset();
const wakingNow = () => SHOWS.find(S => t >= S + WAKE_AT && t < S + WAKE_AT + WAKE);
const go = (g, p) => { g.tx = p.x; g.ty = p.y; };
function step(dt) {
  t += dt;
  while (plan.length && plan[0].at <= t) {
    const p = plan.shift(), g = { x: 4, y: rand(250, 320), s: 'door', until: t + rand(1, 2.5), S: p.S, f: FUT[p.seat] };
    g.in = g.S + rand(0, LOAD - 2); g.out = g.S + LOAD + DREAM + rand(0, OUT);
    go(g, { x: rand(34, 86), y: rand(246, 324) }); G.push(g); total++;
  }
  for (const g of G) {
    if (g.s === 'door' && t >= g.until) { g.s = 'pool'; go(g, spotPool()); }
    else if (g.s === 'pool' && t >= g.in) { g.s = 'tree'; g.f.who = g; go(g, g.f); }
    else if (g.s === 'pool' && Math.random() < dt * .15) go(g, spotPool()); /* people wander round the water */
    else if (g.s === 'tree' && t >= g.out) { g.f.who = null; g.s = 'waking'; go(g, spotWake()); }
    else if (g.s === 'waking' && t >= g.S + WAKE_AT + WAKE) { g.s = 'morn'; g.until = t + Math.max(8, -Math.log(Math.random()) * 40); go(g, spotBar()); }
    else if (g.s === 'morn' && (t >= g.until || (t >= CLOSE && Math.random() < dt * .4))) { g.s = 'out'; go(g, { x: 896, y: rand(496, 522) }); }
  }
  G = G.filter(g => !(g.s === 'out' && g.x > 890));
}

/* ---- drawing ---- */
function room(r, glow) {
  cx.fillStyle = glow ? `rgba(242,160,60,${.05 + glow * .12})` : 'rgba(241,234,220,.025)';
  cx.strokeStyle = 'rgba(210,58,42,.75)'; cx.lineWidth = 1.2;
  cx.beginPath(); cx.roundRect(r.x, r.y, r.w, r.h, 6); cx.fill(); cx.stroke();
  if (!r.name) return;
  cx.fillStyle = 'rgba(241,234,220,.6)'; cx.font = '500 11px "Zen Kaku Gothic New", sans-serif';
  cx.textAlign = 'left'; r.name.split('\n').forEach((ln, i) => cx.fillText(ln.toUpperCase(), r.x + 10, r.y + 18 + i * 13));
}
function draw() {
  cx.setTransform(1, 0, 0, 1, 0, 0);
  cx.fillStyle = '#050403'; cx.fillRect(0, 0, W, H);
  cx.translate(0, OY);
  const ws = wakingNow(), wk = ws ? Math.sin(Math.min(1, (t - ws - WAKE_AT) / 4) * Math.PI / 2) : 0;
  Object.values(R).forEach(r => room(r, r === R.morn ? wk : 0));
  /* pool: one sunken step, water, low couches at the edges */
  cx.strokeStyle = 'rgba(241,234,220,.14)'; cx.beginPath(); cx.ellipse(poolC.x, poolC.y, 52, 98, 0, 0, Math.PI * 2); cx.stroke();
  cx.fillStyle = '#0b1416'; cx.beginPath(); cx.ellipse(poolC.x, poolC.y, 40, 78, 0, 0, Math.PI * 2); cx.fill();
  const rp = (t * 2) % 1; cx.strokeStyle = `rgba(255,74,51,${.6 * (1 - rp)})`; cx.beginPath(); cx.ellipse(poolC.x, poolC.y + 20, 6 + rp * 30, (6 + rp * 30) * 1.8, 0, 0, Math.PI * 2); cx.stroke();
  cx.fillStyle = 'rgba(160,110,60,.4)'; COUCH.forEach(c => { cx.beginPath(); cx.roundRect(c[0], c[1], c[2], c[3], 4); cx.fill(); });
  /* tree */
  cx.strokeStyle = 'rgba(160,110,60,.55)'; cx.lineWidth = 2;
  for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; cx.beginPath(); cx.moveTo(treeC.x, treeC.y); cx.lineTo(treeC.x + Math.cos(a) * 46, treeC.y + Math.sin(a) * 64); cx.stroke(); }
  cx.lineWidth = 1; cx.fillStyle = '#2a3a1c'; cx.beginPath(); cx.ellipse(treeC.x, treeC.y, 18, 24, 0, 0, Math.PI * 2); cx.fill();
  FUT.forEach(f => { cx.fillStyle = f.who ? 'rgba(241,234,220,.08)' : 'rgba(241,234,220,.30)'; cx.beginPath(); cx.arc(f.x, f.y, 2.2, 0, Math.PI * 2); cx.fill(); });
  /* dawn wall at the front of the morning room, bar at the back */
  const d = R.morn, g2 = cx.createLinearGradient(0, d.y + 30, 0, d.y + 62);
  g2.addColorStop(0, `rgba(242,193,78,${.15 + wk * .85})`); g2.addColorStop(1, `rgba(210,58,42,${.1 + wk * .5})`);
  cx.fillStyle = g2; cx.fillRect(d.x + 12, d.y + 38, d.w - 24, 30);
  cx.fillStyle = 'rgba(20,30,34,.9)'; cx.fillRect(d.x + 12, d.y + 70, d.w - 24, 10);
  cx.fillStyle = `rgba(242,193,78,${.08 + wk * .3})`; cx.fillRect(d.x + 12, d.y + 70, d.w - 24, 10);
  cx.strokeStyle = 'rgba(210,58,42,.85)'; cx.lineWidth = 3; cx.beginPath(); for (let x = d.x; x <= d.x + d.w; x += 6) { const yy = 274 + Math.sin(x * .45) * 2; x === d.x ? cx.moveTo(x, yy) : cx.lineTo(x, yy); } cx.stroke(); cx.lineWidth = 1;
  cx.fillStyle = 'rgba(241,234,220,.45)'; cx.font = '500 9px "Zen Kaku Gothic New", sans-serif'; cx.textAlign = 'right';
  cx.fillText('3A · WAKING', d.x + d.w - 10, 262); cx.textAlign = 'center'; cx.fillStyle = 'rgba(210,58,42,.95)'; cx.fillText('CURTAIN', d.x + d.w / 2, 290); cx.textAlign = 'right'; cx.fillStyle = 'rgba(241,234,220,.45)'; cx.fillText('3B · NEW AWAKENING BAR', d.x + d.w - 10, 304);
  cx.fillStyle = 'rgba(160,110,60,.45)'; cx.fillRect(d.x + 14, d.y + 418, d.w - 28, 12);
  /* the glass line and its pulses */
  cx.strokeStyle = 'rgba(255,74,51,.38)'; cx.lineWidth = 1.5; cx.beginPath(); LINE.forEach((p, i) => i ? cx.lineTo(p.x, p.y) : cx.moveTo(p.x, p.y)); cx.stroke(); cx.lineWidth = 1;
  pulses.forEach(p => { /* a red streak with a tail, so it never reads as a guest */
    for (let k = 9; k >= 0; k--) { const q = along(Math.max(0, p * lineLen - k * 6)); cx.fillStyle = `rgba(255,74,51,${1 - k * .1})`; if (!k) { cx.shadowColor = 'rgba(255,74,51,1)'; cx.shadowBlur = 16; } cx.beginPath(); cx.arc(q.x, q.y, k ? 3.2 - k * .22 : 4.6, 0, Math.PI * 2); cx.fill(); cx.shadowBlur = 0; }
  });
  [[lanternA, flashA], [lanternB, flashB]].forEach(([l, f]) => {
    cx.fillStyle = `rgba(255,74,51,${.6 + f * .4})`; cx.shadowColor = 'rgba(255,74,51,1)'; cx.shadowBlur = 6 + f * 22;
    cx.beginPath(); cx.roundRect(l.x - 6, l.y - 9, 12, 18, 4); cx.fill(); cx.shadowBlur = 0;
  });
  for (const g of G) {
    cx.fillStyle = g.s === 'tree' ? 'rgba(242,193,78,.8)' : g.s === 'waking' ? 'rgba(255,236,190,1)' : 'rgba(242,193,78,.95)';
    cx.beginPath(); cx.arc(g.x, g.y, g.s === 'tree' ? 2.2 : 2.4, 0, Math.PI * 2); cx.fill();
  }
}
function move(realDt) {
  const k = Math.min(1, realDt * 2.2);
  for (const g of G) {
    let tx = g.tx, ty = g.ty;
    if (g.s === 'pool' && g.x < R.pool.x) { tx = DOORS.poolIn.x + 8; ty = DOORS.poolIn.y; }
    if (g.s === 'tree' && g.x < R.tree.x) { tx = DOORS.treeIn.x + 8; ty = DOORS.treeIn.y; }
    if (g.s === 'out' && g.y < R.shop.y + 6) { tx = 760; ty = R.shop.y + 26; } /* out through the shop */
    if (g.s === 'waking' && g.x < R.morn.x) { tx = DOORS.mornIn.x + 8; ty = DOORS.mornIn.y; }
    g.x += (tx - g.x) * k; g.y += (ty - g.y) * k;
    if (Math.abs(tx - g.x) < 1.5 && Math.abs(ty - g.y) < 1.5 && (tx !== g.tx || ty !== g.ty)) { g.x = tx + 2; }
  }
  /* the Geiger heartbeat: real-time random clicks, one tube, both lanterns */
  if (Math.random() < realDt / 1.6) { pulses.push(0); flashA = 1; }
  pulses = pulses.map(p => p + realDt / 1.4).filter(p => { if (p >= 1) { flashB = 1; return false; } return true; });
  flashA = Math.max(0, flashA - realDt * 2.5); flashB = Math.max(0, flashB - realDt * 2.5);
}
const fmt = m => { m = Math.floor(m); const h = Math.floor(m / 60), mi = m % 60, hh = ((h + 11) % 12) + 1; return `${hh}:${String(mi).padStart(2, '0')} ${h >= 12 && h < 24 ? 'pm' : 'am'}`; };
function hud() {
  const c = s => G.filter(g => g.s === s).length;
  $('hClock').textContent = t >= CLOSE + 20 && !G.length ? 'night over' : fmt(t);
  $('hTotal').textContent = total;
  $('hPool').textContent = c('pool') + c('door');
  $('hTree').textContent = `${c('tree')} / 300`;
  $('hBar').textContent = c('morn') + c('waking');
  $('hNext').textContent = (() => { const S = SHOWS.find(S => t < S); return S ? fmt(S) : 'last one'; })();
}
let last = performance.now(), visible = true;
new IntersectionObserver(e => { visible = e[0].isIntersecting; }).observe(cv);
function loop(now) {
  const real = Math.min(.1, (now - last) / 1000); last = now;
  if (playing && visible && t < 24 * 60) {
    const mins = real * (speed === 1 ? 2 : 8), n = Math.ceil(mins / .25);
    for (let i = 0; i < n; i++) step(mins / n);
  }
  if (visible) { move(real); draw(); hud(); }
  requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
$('bPlay').onclick = e => { playing = !playing; e.target.setAttribute('aria-pressed', playing); e.target.textContent = playing ? 'playing' : 'paused'; };
$('bFast').onclick = e => { speed = speed === 1 ? 4 : 1; e.target.setAttribute('aria-pressed', speed > 1); e.target.textContent = speed > 1 ? 'fast' : 'faster'; };
$('bReset').onclick = () => reset();
window.__sim = { set per(n) { PER = n; }, step, reset, move, get t() { return t; }, get G() { return G; }, FUT, get total() { return total; } };
})();
