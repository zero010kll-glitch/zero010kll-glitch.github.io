(() => {
  if (matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  const canvas = document.querySelector('canvas');
  const ctx = canvas.getContext('2d');
  let w = 0, h = 0, flakes = [], last = 0;
  const size = () => {
    const k = Math.min(devicePixelRatio || 1, 1.5);
    const nw = canvas.clientWidth, nh = canvas.clientHeight;
    if (nw === w && nh === h) return;
    w = nw; h = nh;
    canvas.width = w * k; canvas.height = h * k;
    ctx.setTransform(k, 0, 0, k, 0, 0);
    flakes = Array.from({ length: Math.round(Math.min(80, w * h / 15000)) }, () => {
      const near = Math.random() ** 3;
      return { x: Math.random() * w, y: Math.random() * h, r: 0.6 + near * 1.4, v: 16 + near * 38, a: 0.12 + Math.random() * 0.26, p: Math.random() * 6.3 };
    });
  };
  const draw = t => {
    requestAnimationFrame(draw);
    const dt = Math.min(0.05, (t - last) / 1000);
    last = t;
    ctx.clearRect(0, 0, w, h);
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
