
(() => {
const cv = document.getElementById('futon'); if (!cv) return;
const cx = cv.getContext('2d'), W = 900, H = 340;
const cap = document.getElementById('fTxt'), num = document.getElementById('fNum');
const GOLD = '242,193,78', CREAM = '241,234,220';
const STEPS = [
  [0, 'A futon is free, so its little light glows gold.'],
  [2, 'The usher at the door points the next guest to the glowing futon.'],
  [5.5, 'They lie down. The pressure pad feels them, and the light goes out.'],
  [7.5, 'About twenty minutes of dreaming under the tree.'],
  [10.5, 'A soft vibration under their back, and the light slowly glows back on.'],
  [12.5, 'They get up and walk to the hall to wait for the dawn. The futon glows gold, free for the next guest.']
];
const LOOP = 16;
const F = [{ x: 300 }, { x: 450 }, { x: 600 }].map(f => ({ ...f, y: 85, w: 96, h: 190 }));
const B = F[1], DOOR = { x: 40, y: 240 }, USHER = { x: 150, y: 250 }, HALL = { x: 880, y: 240 };
const ease = k => k < 0 ? 0 : k > 1 ? 1 : k * k * (3 - 2 * k);
const seg = (t, a, b) => ease((t - a) / (b - a));
const lerp = (a, b, k) => a + (b - a) * k;
function person(x, y, lying, alpha, breathe) {
  cx.save(); cx.translate(x, y); cx.globalAlpha = alpha;
  cx.fillStyle = `rgba(${CREAM},.92)`;
  if (lying > .01) {
    const len = lerp(0, 62, lying), wid = lerp(22, 26, lying) + breathe;
    cx.beginPath(); cx.roundRect(-wid / 2, -len / 2 + 6, wid, len + 6, 12); cx.fill();
    cx.beginPath(); cx.arc(0, -len / 2 - 6, 10, 0, Math.PI * 2); cx.fill();
  } else {
    cx.beginPath(); cx.ellipse(0, 0, 14, 9, 0, 0, Math.PI * 2); cx.fill();
    cx.fillStyle = `rgba(${CREAM},1)`; cx.beginPath(); cx.arc(0, 0, 6.5, 0, Math.PI * 2); cx.fill();
  }
  cx.restore();
}
function futon(f, light, buzz) {
  cx.fillStyle = `rgba(${CREAM},.06)`; cx.strokeStyle = `rgba(${CREAM},.28)`; cx.lineWidth = 1.2;
  cx.beginPath(); cx.roundRect(f.x - f.w / 2, f.y, f.w, f.h, 10); cx.fill(); cx.stroke();
  cx.strokeStyle = `rgba(${GOLD},${.12 + buzz * .5})`; cx.setLineDash([4, 5]);
  cx.beginPath(); cx.roundRect(f.x - f.w / 2 + 12, f.y + 40, f.w - 24, f.h - 56, 6); cx.stroke(); cx.setLineDash([]);
  /* the ember at the head of the futon */
  const lx = f.x, ly = f.y + 18;
  cx.fillStyle = `rgba(${CREAM},.12)`; cx.beginPath(); cx.arc(lx, ly, 6, 0, Math.PI * 2); cx.fill();
  if (light > .01) {
    const g = cx.createRadialGradient(lx, ly, 0, lx, ly, 46);
    g.addColorStop(0, `rgba(${GOLD},${.55 * light})`); g.addColorStop(1, `rgba(${GOLD},0)`);
    cx.fillStyle = g; cx.beginPath(); cx.arc(lx, ly, 46, 0, Math.PI * 2); cx.fill();
    cx.fillStyle = `rgba(${GOLD},${light})`; cx.shadowColor = `rgba(${GOLD},1)`; cx.shadowBlur = 16 * light;
    cx.beginPath(); cx.arc(lx, ly, 6, 0, Math.PI * 2); cx.fill(); cx.shadowBlur = 0;
  }
}
function label(txt, x, y, a = .55, align = 'center') {
  cx.fillStyle = `rgba(${CREAM},${a})`; cx.font = '500 11px "Zen Kaku Gothic New", sans-serif'; cx.textAlign = align; cx.fillText(txt.toUpperCase(), x, y);
}
let t0 = performance.now(), visible = true, step = -1;
new IntersectionObserver(e => { visible = e[0].isIntersecting; if (visible) t0 = performance.now() - 0; }).observe(cv);
function draw(now) {
  requestAnimationFrame(draw);
  if (!visible) return;
  const t = ((now - t0) / 1000) % LOOP, sec = now / 1000;
  cx.setTransform(1, 0, 0, 1, 0, 0); cx.fillStyle = '#050403'; cx.fillRect(0, 0, W, H);
  /* edge of the tree's shadow and the doorways */
  cx.strokeStyle = 'rgba(160,110,60,.35)'; cx.lineWidth = 2;
  for (let i = 0; i < 6; i++) { cx.beginPath(); cx.moveTo(450, -40); cx.quadraticCurveTo(450 + (i - 2.5) * 60, 20, 450 + (i - 2.5) * 160, 70); cx.stroke(); }
  cx.lineWidth = 1;
  cx.fillStyle = 'rgba(210,58,42,.8)'; cx.fillRect(14, 200, 4, 80); cx.fillRect(W - 18, 200, 4, 80);
  label('from the pool', 22, 300, .5, 'left'); label('to the hall', W - 22, 300, .5, 'right');
  /* timeline for the middle futon */
  const walkIn = seg(t, 3.2, 5.4), lie = seg(t, 5.4, 6.6);
  const lightOff = seg(t, 5.8, 7), lightOn = seg(t, 10.8, 12.6), rise = seg(t, 12.6, 13.4), walkOut = seg(t, 13.4, 15.4);
  const light = 1 - lightOff + lightOn;
  const buzz = t > 10.4 && t < 12.6 ? (Math.sin(sec * 40) * .5 + .5) * (1 - seg(t, 12, 12.6)) : 0;
  /* neighbours stay asleep, lights out */
  [F[0], F[2]].forEach((f, i) => { futon(f, 0, 0); person(f.x, f.y + 105, 1, 1, Math.sin(sec * 1.1 + i * 2) * 1.2); });
  futon(B, Math.min(1, light), buzz);
  /* vibration ripples */
  if (buzz > 0 || (t > 10.4 && t < 12.6)) {
    for (let r = 0; r < 3; r++) {
      const p = ((sec * 1.4 + r / 3) % 1);
      cx.strokeStyle = `rgba(${GOLD},${.45 * (1 - p)})`; cx.beginPath(); cx.ellipse(B.x, B.y + 112, 30 + p * 50, 50 + p * 70, 0, 0, Math.PI * 2); cx.stroke();
    }
  }
  /* usher */
  person(USHER.x, USHER.y, 0, 1, 0);
  cx.fillStyle = 'rgba(210,58,42,1)'; cx.beginPath(); cx.arc(USHER.x, USHER.y, 6.5, 0, Math.PI * 2); cx.fill();
  label('usher', USHER.x, USHER.y + 30, .55);
  const point = seg(t, 2, 2.6) * (1 - seg(t, 5, 5.6));
  if (point > 0) {
    cx.strokeStyle = `rgba(${GOLD},${.7 * point})`; cx.setLineDash([3, 6]); cx.lineDashOffset = -sec * 20;
    cx.beginPath(); cx.moveTo(USHER.x + 12, USHER.y - 8); cx.lineTo(B.x - 6, B.y + 26); cx.stroke(); cx.setLineDash([]);
  }
  /* the guest */
  let gx, gy, lying = 0, alpha = 1;
  const arrive = seg(t, 1.6, 3.2);
  /* walk along the aisle below the futons, then up into the free one */
  const path = (pts, k) => { const n = pts.length - 1, i = Math.min(n - 1, Math.floor(k * n)), f = k * n - i; return [lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)]; };
  const AISLE = 312, SPOT = B.y + 112;
  if (t < 3.2) { gx = lerp(DOOR.x - 20, DOOR.x + 60, arrive); gy = DOOR.y; alpha = arrive; }
  else if (t < 5.4) { [gx, gy] = path([[DOOR.x + 60, DOOR.y], [200, AISLE], [B.x, AISLE], [B.x, SPOT]], walkIn); }
  else if (t < 13.4) { gx = B.x; gy = SPOT; lying = lie * (1 - rise); }
  else { [gx, gy] = path([[B.x, SPOT], [B.x, AISLE], [700, AISLE], [HALL.x + 20, HALL.y]], walkOut); alpha = 1 - seg(t, 15, 15.5); }
  if (t > 1.6) person(gx, gy, lying, alpha, lying > .9 ? Math.sin(sec * 1.1) * 1.2 : 0);
  /* the twenty-minute ring */
  const dream = seg(t, 7, 10.4);
  if (t > 6.8 && t < 11) {
    const a = Math.min(1, (t - 6.8) * 2) * (1 - seg(t, 10.4, 11));
    cx.strokeStyle = `rgba(${CREAM},${.15 * a})`; cx.lineWidth = 3; cx.beginPath(); cx.arc(760, 120, 26, 0, Math.PI * 2); cx.stroke();
    cx.strokeStyle = `rgba(${GOLD},${.9 * a})`; cx.beginPath(); cx.arc(760, 120, 26, -Math.PI / 2, -Math.PI / 2 + dream * Math.PI * 2); cx.stroke(); cx.lineWidth = 1;
    cx.globalAlpha = a; label(`${Math.round(dream * 20)} min`, 760, 124, .85); label('dreaming', 760, 168, .5); cx.globalAlpha = 1;
  }
  /* pad label */
  const taken = t > 5.4 && t < 13.4; label(taken ? 'taken' : 'free', B.x, B.y + B.h + 22, taken ? .4 : .85);
  /* caption */
  let s = 0; STEPS.forEach((x, i) => { if (t >= x[0]) s = i; });
  if (s !== step) { step = s; num.textContent = s + 1; cap.textContent = STEPS[s][1]; }
}
requestAnimationFrame(draw);
})();
