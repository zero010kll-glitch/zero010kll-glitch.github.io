(() => {
  const main = document.querySelector('main');
  const stage = document.querySelector('.stage');
  const frames = [...stage.querySelectorAll('picture')];
  const scenes = [...stage.querySelectorAll('.scene')];
  const still = matchMedia('(prefers-reduced-motion:reduce)');
  const STEP = 0.85;
  let shown = 0, busy = false;

  const unit = () => stage.clientHeight * STEP;
  const fit = () => { main.style.height = stage.clientHeight + unit() * (scenes.length - 1) + 'px'; };
  const wanted = () => Math.min(scenes.length - 1, Math.max(0, Math.round(scrollY / unit())));
  const put = i => {
    frames.forEach((f, n) => f.classList.toggle('on', n === i));
    scenes.forEach((s, n) => s.classList.toggle('now', n === i));
    shown = i;
  };
  const update = () => {
    if (busy || wanted() === shown) return;
    if (still.matches) { put(wanted()); return; }
    busy = true;
    stage.classList.add('dark');
    setTimeout(() => {
      put(wanted());
      stage.offsetWidth;
      stage.classList.remove('dark');
      setTimeout(() => { busy = false; update(); }, 260);
    }, 190);
  };
  const go = (i, smooth) => scrollTo({ top: unit() * i, behavior: smooth && !still.matches ? 'smooth' : 'auto' });

  addEventListener('scroll', update, { passive: true });
  addEventListener('resize', () => { const i = shown; fit(); go(i); });
  stage.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#s"]');
    if (!a) return;
    e.preventDefault();
    go(+a.hash.slice(2), true);
  });
  stage.addEventListener('focusin', e => {
    const i = scenes.indexOf(e.target.closest('.scene'));
    if (i >= 0 && i !== shown) go(i);
  });
  fit();
  put(wanted());
  addEventListener('pageshow', () => { fit(); update(); });

  const canvas = stage.querySelector('canvas');
  const ctx = canvas.getContext('2d');
  const inside = new Set(['wound', 'hide']);
  let w = 0, h = 0, flakes = [], last = 0;
  const size = () => {
    const k = Math.min(devicePixelRatio || 1, 1.5);
    w = canvas.clientWidth; h = canvas.clientHeight;
    canvas.width = w * k; canvas.height = h * k;
    ctx.setTransform(k, 0, 0, k, 0, 0);
    const n = Math.round(Math.min(80, w * h / 15000));
    flakes = Array.from({ length: n }, () => {
      const near = Math.random() ** 3;
      return { x: Math.random() * w, y: Math.random() * h, r: 0.6 + near * 1.4, v: 16 + near * 38, a: 0.12 + Math.random() * 0.26, p: Math.random() * 6.3 };
    });
  };
  const draw = t => {
    requestAnimationFrame(draw);
    const dt = Math.min(0.05, (t - last) / 1000);
    last = t;
    ctx.clearRect(0, 0, w, h);
    if (still.matches || inside.has(frames[shown].classList[0])) return;
    ctx.fillStyle = '#cfdbe2';
    for (const f of flakes) {
      f.y += f.v * dt;
      f.x += (Math.sin(t / 2600 + f.p) * 7 - 9) * dt;
      if (f.y > h + 3) { f.y = -3; f.x = Math.random() * w; }
      if (f.x < -3) f.x = w + 3;
      ctx.globalAlpha = f.a;
      ctx.beginPath();
      ctx.arc(f.x, f.y, f.r, 0, 6.3);
      ctx.fill();
    }
  };
  addEventListener('resize', size);
  size();
  requestAnimationFrame(draw);
})();
