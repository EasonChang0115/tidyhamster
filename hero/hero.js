// Small starter for the home page. The still picture is already on the page; three.js is fetched only
// after everything else has loaded, and only when the picture can and may move.
const box = document.querySelector('[data-hero]');
const reduce = matchMedia('(prefers-reduced-motion: reduce)'), dark = matchMedia('(prefers-color-scheme: dark)'), small = matchMedia('(max-width: 52rem)');
const saving = () => navigator.connection?.saveData || matchMedia('(prefers-reduced-data: reduce)').matches;
const webgl = () => { try { const g = document.createElement('canvas').getContext('webgl2'); g?.getExtension('WEBGL_lose_context')?.loseContext(); return !!g; } catch { return false; } };
const load = (src) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });

async function start() {
  if (reduce.matches || saving() || !webgl()) return;
  const stage = box.querySelector('.hero-stage');
  const [{ create }, search, cheer] = await Promise.all([import(box.dataset.scene), load(box.dataset.search), load(box.dataset.cheer)]);
  if (reduce.matches) return;
  let canvas, scene, time, seen = true, frame = 0, last = 0, slow = 0, count = 0, ratio = small.matches ? 1.5 : 2, alive = false, off = false, tired = false, resting = false;

  const awake = () => alive && seen && !resting && !document.hidden;
  const stop = () => { cancelAnimationFrame(frame); frame = 0; last = 0; };
  const wake = () => { if (!frame && awake()) frame = requestAnimationFrame(tick); };
  function tick(now) {
    frame = 0; if (!awake()) return;
    const gap = last ? now - last : 16; last = now;
    time = (time + Math.min(gap, 100) / 1000) % scene.LOOP;
    // Struggling device: draw fewer pixels; if that is not enough, rest on the tidy picture until the visitor comes back to it.
    if (gap < 400) { slow += gap; if (++count === 40) { const mean = slow / 40; slow = count = 0; if (mean > 34) { if (ratio > 1) scene.setRatio(ratio = 1); else if (mean > 60) tired = true; } } }
    scene.draw(time, now);
    if (tired && time >= scene.TIDY && time < scene.SPREAD) { resting = true; stop(); } else wake();
  }
  function build() {
    scene?.dispose(); canvas?.remove();
    const c = canvas = document.createElement('canvas'); c.setAttribute('aria-hidden', 'true'); stage.append(c);
    scene = create({ target: c, poses: { search, cheer }, scheme: dark.matches ? 'dark' : 'light', light: small.matches, maxRatio: ratio });
    time ??= scene.STILL; scene.draw(time, performance.now());
    c.addEventListener('webglcontextlost', () => { if (c === canvas) still(); });
    alive = true; box.classList.add('is-live');
  }
  // Back to the still picture. A browser may take the drawing context from a page in the background; it is made again on return.
  function still() { alive = false; stop(); box.classList.remove('is-live'); scene?.dispose(); canvas?.remove(); scene = canvas = null; }
  function back() { if (off || !seen || document.hidden) return; tired = resting = false; if (!alive) try { build(); } catch { off = true; still(); } wake(); }

  build();
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; seen ? back() : stop(); }, { threshold: 0.15 }).observe(stage);
  document.addEventListener('visibilitychange', () => (document.hidden ? stop() : back()));
  new ResizeObserver(() => { if (alive && stage.clientWidth && stage.clientWidth !== scene.width) { scene.resize(); scene.draw(time, performance.now()); } }).observe(stage);
  dark.addEventListener('change', () => { if (alive) { build(); wake(); } });
  reduce.addEventListener('change', () => { off = reduce.matches; off ? still() : back(); });
  // Pointer reactions only read positions, so scrolling is never blocked.
  const at = (e, tap) => { if (!alive) return; const r = stage.getBoundingClientRect(); scene.aim((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2, tap, performance.now()); wake(); };
  stage.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') at(e, false); }, { passive: true });
  stage.addEventListener('pointerleave', () => { if (alive) { scene.leave(); wake(); } }, { passive: true });
  stage.addEventListener('click', (e) => { at(e, true); if (e.pointerType !== 'mouse') setTimeout(() => { if (alive) { scene.leave(); wake(); } }, 700); });
  wake();
}
if (box) {
  const soon = () => (window.requestIdleCallback ? requestIdleCallback(go, { timeout: 2500 }) : setTimeout(go, 400));
  const go = () => { const o = new IntersectionObserver(([e]) => { if (e.isIntersecting) { o.disconnect(); start().catch(() => {}); } }); o.observe(box); };
  document.readyState === 'complete' ? soon() : addEventListener('load', soon, { once: true });
}
