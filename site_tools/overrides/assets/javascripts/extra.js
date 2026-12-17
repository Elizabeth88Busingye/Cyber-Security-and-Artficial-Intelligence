// Cyber Security & AI — small animation helpers. Original work, MIT.
(function () {
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const hero = document.querySelector(".cs-hero");
  if (hero) document.body.classList.add("cs-home");

  // 1. Reveal content blocks as they scroll into view. A data attribute is used
  //    instead of a class so Material's `table:not([class])` styles still apply.
  const blocks = document.querySelectorAll(
    ".md-content__inner > h2, .md-content__inner > table, .md-content__inner > .admonition, " +
    ".md-content__inner > details, .md-content__inner > pre, .md-content__inner > .highlight, .cs-card"
  );
  if (!reduce && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.dataset.csReveal = "in"; io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    blocks.forEach((el) => {
      // Only hide what is below the fold, so nothing flashes on load.
      if (el.getBoundingClientRect().top > window.innerHeight) { el.dataset.csReveal = "wait"; io.observe(el); }
    });
  }

  if (!hero) return;

  // 2. Count-up numbers in the hero.
  hero.querySelectorAll("[data-count]").forEach((el) => {
    const end = +el.dataset.count;
    if (reduce) return;
    const t0 = performance.now(), dur = 1400;
    const step = (t) => {
      const p = Math.min(1, (t - t0) / dur);
      el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    };
    el.textContent = "0";
    requestAnimationFrame(step);
  });

  // 3. Typewriter words.
  const type = hero.querySelector(".cs-type");
  if (type) {
    const words = type.dataset.words.split("|");
    if (reduce) { type.textContent = words[words.length - 1]; }
    else {
      let w = 0, i = 0, del = false;
      const tick = () => {
        const word = words[w];
        i += del ? -1 : 1;
        type.textContent = word.slice(0, i);
        let wait = del ? 45 : 95;
        if (!del && i === word.length) { del = true; wait = 1500; }
        else if (del && i === 0) { del = false; w = (w + 1) % words.length; wait = 300; }
        setTimeout(tick, wait);
      };
      tick();
    }
  }

  // 4. Drifting "network" of connected points behind the hero.
  const canvas = hero.querySelector(".cs-hero__net");
  if (!canvas || reduce) return;
  const ctx = canvas.getContext("2d");
  let w, h, pts, dpr = Math.min(window.devicePixelRatio || 1, 2), running = true;
  const resize = () => {
    w = hero.clientWidth; h = hero.clientHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const n = Math.round(Math.min(70, (w * h) / 14000));
    pts = Array.from({ length: n }, () => ({
      x: Math.random() * w, y: Math.random() * h,
      vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35,
    }));
  };
  const draw = () => {
    if (!running) return;
    ctx.clearRect(0, 0, w, h);
    for (const p of pts) {
      p.x += p.vx; p.y += p.vy;
      if (p.x < 0 || p.x > w) p.vx *= -1;
      if (p.y < 0 || p.y > h) p.vy *= -1;
    }
    for (let a = 0; a < pts.length; a++) {
      for (let b = a + 1; b < pts.length; b++) {
        const dx = pts[a].x - pts[b].x, dy = pts[a].y - pts[b].y, d = dx * dx + dy * dy;
        if (d < 14000) {
          ctx.strokeStyle = `rgba(103,232,249,${(1 - d / 14000) * .35})`;
          ctx.beginPath(); ctx.moveTo(pts[a].x, pts[a].y); ctx.lineTo(pts[b].x, pts[b].y); ctx.stroke();
        }
      }
    }
    ctx.fillStyle = "rgba(165,243,252,.8)";
    for (const p of pts) { ctx.beginPath(); ctx.arc(p.x, p.y, 1.6, 0, 6.283); ctx.fill(); }
    requestAnimationFrame(draw);
  };
  resize(); draw();
  window.addEventListener("resize", resize);
  // Pause when the hero is off screen to save battery.
  new IntersectionObserver(([e]) => {
    const was = running; running = e.isIntersecting;
    if (running && !was) draw();
  }).observe(hero);
})();
