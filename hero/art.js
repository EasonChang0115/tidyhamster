// Every photo in the hero is drawn here. No real photographs are used.
const INK = '#3D2C29';
export function canvas(w, h) { const c = document.createElement('canvas'); c.width = Math.round(w); c.height = Math.round(h); return c; }
const line = (g, w = 0.022) => { g.strokeStyle = INK; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; };
const shape = (g, fill, path, stroke = true) => { g.beginPath(); path(g); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) g.stroke(); };
const circle = (x, y, r) => (g) => g.arc(x, y, r, 0, 7);
const sky = (g, c) => { g.fillStyle = c; g.fillRect(-0.1, -0.1, 1.2, 1.2); };

// Each scene draws in a 1x1 square. v shifts the framing so "similar" photos really differ a little.
export const SCENES = {
  sea(g, v = 0) {
    sky(g, '#FFD9C7'); shape(g, '#FFF3D6', circle(0.74 - v * 0.1, 0.27, 0.12));
    shape(g, '#8CC9BE', (p) => { p.moveTo(-0.1, 0.56); p.lineTo(1.1, 0.56); p.lineTo(1.1, 1.1); p.lineTo(-0.1, 1.1); p.closePath(); });
    const x = 0.4 + v * 0.13;
    shape(g, '#FFFDF9', (p) => { p.moveTo(x, 0.2); p.lineTo(x, 0.55); p.lineTo(x - 0.2, 0.55); p.closePath(); });
    shape(g, '#E58A78', (p) => { p.moveTo(x + 0.04, 0.29); p.lineTo(x + 0.04, 0.55); p.lineTo(x + 0.17, 0.55); p.closePath(); });
    shape(g, '#B8466A', (p) => { p.moveTo(x - 0.24, 0.6); p.lineTo(x + 0.24, 0.6); p.quadraticCurveTo(x + 0.18, 0.74, x + 0.08, 0.74); p.lineTo(x - 0.12, 0.74); p.quadraticCurveTo(x - 0.2, 0.72, x - 0.24, 0.6); });
    g.strokeStyle = '#E9F7F3'; g.beginPath(); for (const [a, b] of [[0.12, 0.85], [0.6, 0.87], [0.78, 0.69]]) { g.moveTo(a, b); g.quadraticCurveTo(a + 0.06, b - 0.05, a + 0.12, b); } g.stroke();
  },
  cake(g, v = 0) {
    sky(g, '#F3D3DA'); shape(g, '#FFF8F1', (p) => { p.moveTo(-0.1, 0.78); p.lineTo(1.1, 0.78); p.lineTo(1.1, 1.1); p.lineTo(-0.1, 1.1); p.closePath(); });
    const x = 0.5 + v * 0.1;
    shape(g, '#8CC9BE', (p) => p.ellipse(x, 0.83, 0.39, 0.07, 0, 0, 7));
    shape(g, '#E9B98F', (p) => p.roundRect(x - 0.29, 0.47, 0.58, 0.35, 0.05));
    shape(g, '#FFFDF9', (p) => { p.moveTo(x - 0.31, 0.55); p.quadraticCurveTo(x - 0.31, 0.41, x - 0.2, 0.41); p.lineTo(x + 0.2, 0.41); p.quadraticCurveTo(x + 0.31, 0.41, x + 0.31, 0.55); for (let i = 0; i < 4; i++) p.quadraticCurveTo(x + 0.31 - 0.0775 - i * 0.155, 0.7 - (i % 2) * 0.05, x + 0.31 - 0.155 * (i + 1), 0.55); });
    for (const [d, c] of [[-0.14, '#B8466A'], [0.02, '#8CC9BE'], [0.17, '#F2C35B']]) {
      shape(g, c, (p) => p.roundRect(x + d - 0.02, 0.27, 0.04, 0.14, 0.01));
      shape(g, '#FFE08A', (p) => { p.moveTo(x + d, 0.14); p.quadraticCurveTo(x + d + 0.055 + v * 0.03, 0.22, x + d, 0.25); p.quadraticCurveTo(x + d - 0.055 + v * 0.03, 0.22, x + d, 0.14); });
    }
  },
  cat(g, v = 0) {
    sky(g, '#CDE3DC'); shape(g, '#F6E3D6', (p) => p.rect(-0.1, 0.8, 1.2, 0.4));
    const x = 0.5 + v * 0.05, fur = '#F2C48D';
    shape(g, fur, (p) => { p.moveTo(x + 0.24, 0.8); p.quadraticCurveTo(x + 0.47, 0.8, x + 0.4, 0.55); p.quadraticCurveTo(x + 0.5, 0.86, x + 0.2, 0.89); });
    shape(g, fur, (p) => p.ellipse(x, 0.74, 0.27, 0.23, 0, 0, 7));
    shape(g, fur, (p) => { p.moveTo(x - 0.24, 0.38); p.lineTo(x - 0.22, 0.13); p.lineTo(x - 0.07, 0.23); p.lineTo(x + 0.07, 0.23); p.lineTo(x + 0.22, 0.13); p.lineTo(x + 0.24, 0.38); p.bezierCurveTo(x + 0.26, 0.68, x - 0.26, 0.68, x - 0.24, 0.38); });
    shape(g, INK, circle(x - 0.1, 0.39, 0.018)); shape(g, INK, circle(x + 0.1, 0.39, 0.018));
    shape(g, null, (p) => { p.moveTo(x - 0.05, 0.47); p.quadraticCurveTo(x - 0.02, 0.51, x, 0.47); p.quadraticCurveTo(x + 0.02, 0.51, x + 0.05, 0.47); });
    g.strokeStyle = '#D08F55'; g.beginPath(); for (const d of [-0.05, 0, 0.05]) { g.moveTo(x + d, 0.25); g.lineTo(x + d, 0.31); } g.stroke();
  },
  hills(g) {
    sky(g, '#FFEFC2'); shape(g, '#E58A78', circle(0.3, 0.3, 0.11));
    shape(g, '#A9D3BC', (p) => { p.moveTo(-0.1, 0.72); p.lineTo(0.28, 0.42); p.lineTo(0.5, 0.6); p.lineTo(0.74, 0.32); p.lineTo(1.1, 0.68); p.lineTo(1.1, 1.1); p.lineTo(-0.1, 1.1); p.closePath(); });
    shape(g, '#6FAE8E', (p) => { p.moveTo(-0.1, 0.8); p.quadraticCurveTo(0.35, 0.62, 1.1, 0.84); p.lineTo(1.1, 1.1); p.lineTo(-0.1, 1.1); p.closePath(); });
    for (const [x, y] of [[0.2, 0.78], [0.33, 0.82]]) { shape(g, '#2B7254', (p) => { p.moveTo(x, y - 0.2); p.lineTo(x + 0.07, y); p.lineTo(x - 0.07, y); p.closePath(); }); }
  },
  noodles(g) {
    sky(g, '#F2B9A4');
    shape(g, '#FFF8F1', (p) => { p.moveTo(0.14, 0.5); p.quadraticCurveTo(0.17, 0.86, 0.4, 0.88); p.lineTo(0.62, 0.88); p.quadraticCurveTo(0.85, 0.86, 0.88, 0.5); p.closePath(); });
    shape(g, '#F2C35B', (p) => p.ellipse(0.51, 0.5, 0.37, 0.13, 0, 0, 7));
    shape(g, '#FFFDF9', (p) => p.ellipse(0.37, 0.48, 0.1, 0.06, 0, 0, 7)); shape(g, '#E99A3C', (p) => p.ellipse(0.37, 0.48, 0.04, 0.027, 0, 0, 7));
    shape(g, '#6FAE8E', (p) => p.ellipse(0.62, 0.47, 0.09, 0.04, 0.4, 0, 7));
    g.lineWidth = 0.034; g.beginPath(); g.moveTo(0.62, 0.45); g.lineTo(0.92, 0.08); g.moveTo(0.7, 0.47); g.lineTo(1.0, 0.14); g.stroke();
  },
  flower(g) {
    sky(g, '#E3DAF8'); shape(g, '#FFF8F1', (p) => p.rect(-0.1, 0.84, 1.2, 0.4));
    shape(g, null, (p) => { p.moveTo(0.5, 0.64); p.lineTo(0.5, 0.36); });
    shape(g, '#6FAE8E', (p) => { p.moveTo(0.5, 0.58); p.quadraticCurveTo(0.72, 0.58, 0.72, 0.42); p.quadraticCurveTo(0.54, 0.42, 0.5, 0.58); });
    for (let i = 0; i < 6; i++) shape(g, '#F2C35B', circle(0.5 + Math.cos(i * 1.047) * 0.12, 0.28 + Math.sin(i * 1.047) * 0.12, 0.075));
    shape(g, '#A8653F', circle(0.5, 0.28, 0.08));
    shape(g, '#E58A78', (p) => { p.moveTo(0.3, 0.64); p.lineTo(0.7, 0.64); p.lineTo(0.64, 0.9); p.lineTo(0.36, 0.9); p.closePath(); });
  },
};

const PAD = 5; // transparent edge, so the paper edge is anti-aliased when it turns
export const PRINT = { w: 1.75, h: 2.05 };

export function print(scene, v, blurry, px) {
  const c = canvas(px, px * PRINT.h / PRINT.w), g = c.getContext('2d'), W = c.width, H = c.height, k = W / PRINT.w, b = 0.05 * k;
  g.lineJoin = 'round';
  g.beginPath(); g.roundRect(PAD, PAD, W - PAD * 2, H - PAD * 2, 0.07 * k); g.fillStyle = '#FFFCF7'; g.fill(); g.strokeStyle = INK; g.lineWidth = b; g.save(); g.clip(); g.lineWidth = b * 2; g.stroke(); g.restore();
  const m = 0.17 * k, s = W - m * 2;
  let art = canvas(s, s), a = art.getContext('2d');
  a.scale(s, s); line(a); SCENES[scene](a, v);
  if (blurry) { // shrink and enlarge: works in every browser, unlike canvas filters
    for (const n of [9, 15]) { const t = canvas(n * 1.6, n * 1.6), q = t.getContext('2d'); q.imageSmoothingQuality = 'high'; q.drawImage(art, 0, 0, t.width, t.height); art = canvas(s, s); a = art.getContext('2d'); a.imageSmoothingQuality = 'high'; a.drawImage(t, 0, 0, s, s); }
  }
  g.drawImage(art, m, m); g.strokeStyle = INK; g.lineWidth = b * 0.8; g.strokeRect(m, m, s, s);
  return c;
}
export function screenshot(px) {
  const c = canvas(px * 0.66, px * 1.17), g = c.getContext('2d'), W = c.width, H = c.height, b = px * 0.028;
  g.beginPath(); g.roundRect(PAD, PAD, W - 10, H - 10, W * 0.1); g.fillStyle = '#F1ECFB'; g.fill(); g.save(); g.clip(); g.strokeStyle = INK; g.lineWidth = b * 2; g.stroke(); g.restore();
  const bubble = (x, y, w, h, f) => { g.beginPath(); g.roundRect(x * W, y * H, w * W, h * H, W * 0.07); g.fillStyle = f; g.fill(); };
  bubble(0.14, 0.09, 0.4, 0.045, '#B9A8F2'); bubble(0.14, 0.2, 0.55, 0.11, '#FFFFFF'); bubble(0.33, 0.35, 0.53, 0.08, '#B9A8F2'); bubble(0.14, 0.48, 0.6, 0.18, '#FFFFFF'); bubble(0.42, 0.71, 0.44, 0.08, '#B9A8F2'); bubble(0.14, 0.86, 0.72, 0.05, '#FFFFFF');
  return c;
}
export function receipt(px) {
  const c = canvas(px * 0.68, px * 1.2), g = c.getContext('2d'), W = c.width, H = c.height, b = px * 0.028, n = 6, z = (W - 12) / n;
  g.beginPath(); g.moveTo(6, 8); g.lineTo(W - 6, 8); g.lineTo(W - 6, H - 22); for (let i = 0; i < n; i++) { g.lineTo(W - 6 - z * (i + 0.5), H - 8); g.lineTo(W - 6 - z * (i + 1), H - 22); } g.closePath();
  g.fillStyle = '#FFFFFF'; g.fill(); g.strokeStyle = INK; g.lineWidth = b; g.lineJoin = 'round'; g.stroke();
  g.lineCap = 'round'; const row = (y, x0, x1, col = '#CDB9AC', w = b * 1.1) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(x0 * W, y * H); g.lineTo(x1 * W, y * H); g.stroke(); };
  row(0.13, 0.3, 0.7, INK, b * 1.3); for (const y of [0.27, 0.36, 0.45, 0.54]) { row(y, 0.18, 0.52); row(y, 0.7, 0.82); } row(0.68, 0.18, 0.4, INK, b * 1.3); row(0.68, 0.62, 0.82, INK, b * 1.3);
  return c;
}
export function phone(px, w, h, theme, slots) {
  const c = canvas(px, px * h / w), g = c.getContext('2d'), k = c.width / w;
  const rr = (x, y, a, b, r) => { g.beginPath(); g.roundRect(x * k, y * k, a * k, b * k, r * k); };
  rr(0.02, 0.02, w - 0.04, h - 0.04, 0.72); g.fillStyle = theme.frame; g.fill();
  rr(0.2, 0.2, w - 0.4, h - 0.4, 0.56); g.fillStyle = theme.screen; g.fill();
  rr(w / 2 - 0.5, 0.34, 1, 0.26, 0.13); g.fillStyle = theme.frame; g.fill();
  g.setLineDash([0.13 * k, 0.13 * k]); g.lineWidth = 0.035 * k; g.strokeStyle = theme.slot;
  for (const s of slots) { rr(w / 2 + s.x - PRINT.w / 2 + 0.06, h / 2 - s.y - PRINT.h / 2 + 0.06, PRINT.w - 0.12, PRINT.h - 0.12, 0.09); g.fillStyle = theme.slotFill; g.fill(); g.stroke(); }
  return c;
}
export function panel(px, w, h, fill, icon) { // one side of the box
  const c = canvas(px, px * h / w), g = c.getContext('2d'), k = c.width / w, b = 0.055 * k;
  g.beginPath(); g.roundRect(3, 3, c.width - 6, c.height - 6, 0.05 * k); g.fillStyle = fill; g.fill(); g.save(); g.clip(); g.strokeStyle = INK; g.lineWidth = b * 2; g.stroke(); g.restore();
  if (icon) { // drawn tall because the side is seen from above
    const x = c.width / 2, y = c.height / 2, u = c.height * 0.2, t = c.height * 0.33; g.lineWidth = b; g.lineCap = g.lineJoin = 'round'; g.beginPath();
    g.moveTo(x - u, y - t * 0.6); g.lineTo(x + u, y - t * 0.6); g.moveTo(x - u * 0.4, y - t * 0.6); g.lineTo(x - u * 0.4, y - t); g.lineTo(x + u * 0.4, y - t); g.lineTo(x + u * 0.4, y - t * 0.6);
    g.moveTo(x - u * 0.76, y - t * 0.6); g.lineTo(x - u * 0.6, y + t); g.lineTo(x + u * 0.6, y + t); g.lineTo(x + u * 0.76, y - t * 0.6); g.stroke();
  }
  return c;
}
export function check(px) {
  const c = canvas(px, px), g = c.getContext('2d'); g.lineCap = g.lineJoin = 'round';
  g.beginPath(); g.arc(px / 2, px / 2, px * 0.42, 0, 7); g.fillStyle = '#2B7254'; g.fill(); g.lineWidth = px * 0.07; g.strokeStyle = '#FFFCF7'; g.stroke();
  g.lineWidth = px * 0.1; g.beginPath(); g.moveTo(px * 0.32, px * 0.52); g.lineTo(px * 0.45, px * 0.65); g.lineTo(px * 0.69, px * 0.38); g.stroke();
  return c;
}
export function shadow([red, green, blue], round = false) { // soft rounded rectangle, or a soft disc
  const c = canvas(64, 64), g = c.getContext('2d'), d = g.createImageData(64, 64);
  for (let y = 0; y < 64; y++) for (let x = 0; x < 64; x++) { const e = (a) => { const t = Math.min(1, Math.max(0, (1 - Math.abs(a / 31.5 - 1)) / (round ? 0.6 : 0.3))); return t * t * (3 - 2 * t); }; const i = (y * 64 + x) * 4; d.data[i] = red; d.data[i + 1] = green; d.data[i + 2] = blue; d.data[i + 3] = 255 * (round ? e(31.5 + Math.min(31.5, Math.hypot(x - 31.5, y - 31.5))) : e(x) * e(y)); }
  g.putImageData(d, 0, 0); return c;
}
