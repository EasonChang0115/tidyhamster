// Small starter for the home page. The still picture is already on the page; three.js is fetched only
// after everything else has loaded, and only when the picture can and may move.
const box = document.querySelector('[data-hero]');
const reduce = matchMedia('(prefers-reduced-motion: reduce)'), dark = matchMedia('(prefers-color-scheme: dark)'), small = matchMedia('(max-width: 52rem)');
const saving = () => navigator.connection?.saveData || matchMedia('(prefers-reduced-data: reduce)').matches;
const webgl = () => { try { const g = document.createElement('canvas').getContext('webgl2'); g?.getExtension('WEBGL_lose_context')?.loseContext(); return !!g; } catch { return false; } };
const load = (src) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });

async function start() {
  if (reduce.matches || saving() || !webgl()) return;
  const button = box.querySelector('button'), label = button.querySelector('span'), stage = box.querySelector('.hero-stage');
  const [{ create }, search, cheer] = await Promise.all([import(box.dataset.scene), load(box.dataset.search), load(box.dataset.cheer)]);
  if (reduce.matches) return;
  let canvas, scene, time, back = 1, paused = false, seen = true, frame = 0, last = 0, slow = 0, count = 0, ratio = small.matches ? 1.5 : 2, alive = true;

  const say = (state) => { button.dataset.state = state; label.textContent = button.dataset[state]; };
  const awake = () => alive && seen && !document.hidden;
  const stop = () => { cancelAnimationFrame(frame); frame = 0; last = 0; };
  const wake = () => { if (!frame && awake()) frame = requestAnimationFrame(tick); };
  function tick(now) {
    frame = 0; if (!awake()) return;
    const gap = last ? now - last : 16; last = now;
    if (!paused) { const step = Math.min(gap, 50) / 1000; if (back < 1) back = Math.min(1, back + step / 1.5); else time = Math.min(scene.END, time + step); }
    // Struggling device: draw fewer pixels, then show the finished result instead of a stutter.
    if (gap < 400) { slow += gap; if (++count === 40) { const mean = slow / 40; slow = count = 0; if (mean > 34) { if (ratio > 1) scene.setRatio(ratio = 1); else if (mean > 60) time = scene.END; } } }
    const moving = scene.draw(time, back, now), ended = time >= scene.END;
    if (ended && button.dataset.state !== 'replay') say('replay');
    if ((!paused && !ended) || moving) wake(); else last = 0;
  }
  function build() {
    scene?.dispose(); canvas?.remove();
    canvas = document.createElement('canvas'); canvas.setAttribute('aria-hidden', 'true'); stage.append(canvas);
    scene = create({ target: canvas, poses: { search, cheer }, scheme: dark.matches ? 'dark' : 'light', light: small.matches, maxRatio: ratio });
    time ??= scene.STILL; scene.draw(time, back, performance.now());
    canvas.addEventListener('webglcontextlost', quit);
  }
  function quit() { if (!alive) return; alive = false; stop(); box.classList.remove('is-live'); button.hidden = true; const c = canvas; setTimeout(() => { c.remove(); scene.dispose(); }, 400); }

  build(); say('pause'); button.hidden = false; box.classList.add('is-live');
  button.addEventListener('click', () => {
    if (time >= scene.END) { time = 0; back = 0; paused = false; } else paused = !paused;
    say(paused ? 'play' : 'pause'); wake();
  });
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; seen ? wake() : stop(); }, { threshold: 0.15 }).observe(stage);
  document.addEventListener('visibilitychange', () => (document.hidden ? stop() : wake()));
  new ResizeObserver(() => { if (alive && stage.clientWidth && stage.clientWidth !== scene.width) { scene.resize(); scene.draw(time, back, performance.now()); } }).observe(stage);
  dark.addEventListener('change', () => { if (alive) { build(); wake(); } });
  reduce.addEventListener('change', () => { if (reduce.matches) quit(); });
  // Pointer reactions only read positions, so scrolling is never blocked.
  const at = (e, tap) => { if (!alive || paused) return; const r = stage.getBoundingClientRect(); scene.aim((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2, tap, performance.now()); wake(); };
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
