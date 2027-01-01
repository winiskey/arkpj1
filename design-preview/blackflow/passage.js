"use strict";

// Screen-space wipes and stage artwork use separate coordinates. A tall screen
// keeps the full medallion and extends the sky above and below it.
function createPassagePainter(canvas) {
  const ctx = canvas.getContext("2d");
  const tau = Math.PI * 2;
  const clamp = (x) => Math.min(1, Math.max(0, x));
  const ease = (n) => n * n * (3 - 2 * n);
  const ramp = (time, a, b) => ease(clamp((time - a) / (b - a)));
  const images = {};
  const textures = ["wash", "depths", "seed", "fawn", "wisp", "stag", "eclipse"];
  const silhouettes = {};
  for (const name of textures) {
    const img = new Image();
    images[name] = img;
    img.src = "art/" + name + ".webp";
  }

  function tinted(name, color) {
    const key = name + color;
    if (silhouettes[key]) return silhouettes[key];
    const img = images[name];
    if (!img.naturalWidth) return img;
    const plate = document.createElement("canvas");
    plate.width = 288;
    plate.height = Math.round(288 * img.naturalHeight / img.naturalWidth);
    const brush = plate.getContext("2d");
    brush.drawImage(img, 0, 0, plate.width, plate.height);
    brush.globalCompositeOperation = "source-in";
    brush.fillStyle = color;
    brush.fillRect(0, 0, plate.width, plate.height);
    silhouettes[key] = plate;
    return plate;
  }

  function fit(img, fullWidth, fullHeight, color) {
    if (!img.naturalWidth) {
      ctx.fillStyle = color;
      ctx.fillRect(0, 0, fullWidth, fullHeight);
      return;
    }
    const ratio = Math.max(fullWidth / img.naturalWidth, fullHeight / img.naturalHeight);
    const w = Math.ceil(img.naturalWidth * ratio);
    const h = Math.ceil(img.naturalHeight * ratio);
    ctx.drawImage(img, (fullWidth - w) / 2, (fullHeight - h) / 2, w, h);
  }

  function stamp(image, x, y, w, angle = 0, mirror = false) {
    const width = image.naturalWidth ?? image.width;
    if (!width || w < .05) return;
    const h = w * (image.naturalHeight ?? image.height) / width;
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(angle);
    if (mirror) ctx.scale(-1, 1);
    ctx.drawImage(image, -w / 2, -h / 2, w, h);
    ctx.restore();
  }

  function line(x, y, x1, y1, color, weight = 1) {
    ctx.strokeStyle = color;
    ctx.lineWidth = weight;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x1, y1);
    ctx.stroke();
  }

  function star(x, y, size, color) {
    ctx.beginPath();
    for (let i = 0; i < 8; i++) {
      const r = i % 2 ? .18 * size : size;
      ctx.lineTo(x + r * Math.cos(i * tau / 8), y + 1.37 * r * Math.sin(i * tau / 8));
    }
    ctx.closePath();
    ctx.fillStyle = color;
    ctx.fill();
  }

  function halo(x, y, radius, center) {
    if (radius < .01) return;
    const gradient = ctx.createRadialGradient(x, y, 0, x, y, radius);
    gradient.addColorStop(0, center);
    gradient.addColorStop(1, "transparent");
    ctx.fillStyle = gradient;
    ctx.fillRect(x - radius, y - radius, radius * 2, radius * 2);
  }

  function armillary(p, color, scroll, radius) {
    if (p <= 0) return;
    ctx.save();
    ctx.scale(.77 + p * .23, .77 + p * .23);
    ctx.rotate(scroll * .32);
    ctx.strokeStyle = color;
    for (let i = 0; i < 4; i++) {
      ctx.beginPath();
      const direction = i % 2 ? 1 : -1;
      const r = radius * [1, .95, 1.36, 1.6][i];
      const short = i > 1 ? r * [.32, .22][i - 2] : r;
      const tilt = direction * (.36 + .09 * scroll);
      const start = scroll * direction + i * 1.8;
      ctx.ellipse(0, 0, r, short, tilt, start, start + tau * p * (.92 - .09 * i));
      ctx.lineWidth = i === 0 ? 1.42 : .86;
      ctx.stroke();
      const x = r * Math.cos(start);
      const y = short * Math.sin(start);
      star(x * Math.cos(tilt) - y * Math.sin(tilt), x * Math.sin(tilt) + y * Math.cos(tilt), 5 + i * 1.44, color);
    }
    for (let n = 0; n < 86 * p; n++) {
      const a = n * tau / 86;
      const r = radius * 1.06;
      const length = n % 7 === 0 ? 10 : 3;
      line(r * Math.cos(a), r * Math.sin(a), (r + length) * Math.cos(a), (r + length) * Math.sin(a), color, .86);
    }
    ctx.restore();
  }

  // A fluid edge sweeps down from a narrow cleft. The smaller strips run ahead
  // of the main flood so the paper edge has visible strands and droplets.
  function cleft(p, w, h) {
    ctx.beginPath();
    if (p >= 1) {
      ctx.rect(0, 0, w, h);
      return;
    }
    if (p === 0) return;
    const silhouette = [];
    for (const side of [-1, 1]) {
      const edge = (v, offset) => {
        const height = v * h;
        const s = p * 1.64 - .52 * v;
        const t = Math.max(0, s);
        const ripple = Math.sin(v * 18 + p * 4 + side) + .47 * Math.cos(v * 39 + p * 8) +
          .3 * Math.sin(v * 105 + side * 4.1) + .23 * Math.cos(v * 197 + p * 7);
        const notch = (Math.sin(v * 7 + side * 2.7 + p * 4) + .36 * ripple) * .052 * Math.min(1, t * 7);
        const flow = .023 * Math.sin(v * 9 + p * 3);
        return [( .5 + flow + side * (t * .605 + notch + offset)) * w, height];
      };
      const length = Math.min(1.02, p * 1.64 / .52);
      const steps = 190;
      for (let j = 0; j <= steps; j++) {
        const index = side < 0 ? j : steps - j;
        silhouette.push(edge(length * index / steps, 0));
      }
      for (let i = 0; i < 21; i++) {
        const v = ((i * .3183 + .074 + p * .16) % 1) * length;
        const x = (.02 + .047 * Math.abs(Math.sin(i * 5 + side))) * Math.min(1, p * 4);
        const height = Math.min(.09, length - v);
        ctx.moveTo(...edge(v, x));
        ctx.quadraticCurveTo(...edge(v + height * .47, x + .012), ...edge(v + height, x - .012));
        ctx.quadraticCurveTo(...edge(v + height * .51, x - .009), ...edge(v, x));
        ctx.closePath();
      }
    }
    ctx.moveTo(...silhouette[0]);
    for (const point of silhouette) ctx.lineTo(...point);
    ctx.closePath();
  }

  function seedOnPaper(t, w, h, unit) {
    fit(images.wash, w, h, "#ddd6c9");
    ctx.save();
    ctx.translate(w / 2, h / 2);
    ctx.scale(unit, unit);
    const growth = ramp(t, .055, .39);
    const dissolve = 1 - ramp(t, .43, .58);
    ctx.globalAlpha *= dissolve;
    armillary(growth, "#956639b0", -t * 2.75, 186);
    for (const side of [-1, 1]) {
      const k = ramp(t, .14, .355);
      line(side * 42, 18, side * (49 + k * 565), 18, "#76512d94", .89);
      for (const [i, name] of ["stag", "wisp", "fawn"].entries()) {
        const movement = ramp(t, .08 + .04 * i, .32 + .05 * i);
        const x = (338 + i * 103 + 210 * (1 - movement) - t * 122) * side;
        ctx.save();
        ctx.globalAlpha *= movement * .89;
        const leap = Math.sin(i * 2 + t * 16);
        stamp(tinted(name, "#201d27"), x, 20 - 39 * movement - 9 * leap, movement * [74, 93, 79][i], (.04 + .13 * leap) * side, side < 0);
        star(x + 54 * side, 18, 5, "#a37343");
        ctx.restore();
      }
    }
    stamp(images.seed, 0, 24 * growth, 545 * growth, .025 * Math.sin(t * 11));
    halo(0, -5, growth * 86, "#ffaf4760");
    star(0, -4 * growth, 47 * growth, "#fffae5");
    ctx.restore();
  }

  function alignCaption(label, caption, y, progress) {
    ctx.save();
    ctx.globalAlpha *= progress;
    ctx.translate(0, y + 26 * (1 - progress));
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillStyle = "#ebc88e";
    // Keep the caption legible. The V101 marks sit on the two outer rules.
    if (document.documentElement.classList.contains("has-voynich")) {
      ctx.font = 'normal 18px "Voynich 123"';
      ctx.fillText("8az ae 1coe 8ae", -279, -12, 132);
      ctx.fillText("fa19s 9hae ay Akam", 279, -12, 132);
    }
    ctx.font = 'normal 36px "Blackflow Folia", Georgia, serif';
    ctx.fillText(caption, 0, -59);
    ctx.font = '600 52px "Noto Serif SC","Songti SC","SimSun",serif';
    ctx.fillStyle = "#fff8e9";
    ctx.shadowColor = "#99ede19e";
    ctx.shadowBlur = 12;
    ctx.fillText([...label].join(" "), 0, 7);
    ctx.shadowBlur = 0;
    for (const sign of [-1, 1]) {
      const tip = 206 + 159 * progress;
      line(sign * 159, 9, sign * tip, 9, "#dbb372c8", 1.2);
      star(sign * 187, 9, 8, "#f2cd84");
      star(sign * (tip + 17), 9, 5, "#f2cd84");
    }
    ctx.restore();
  }

  function constellation(t, w, h, unit, chapter) {
    const intro = chapter.type === "intro";
    const p = intro ? ramp(t, .46, .71) : ramp(t, .02, .44);
    const glow = chapter.color || "#56bdaa";
    fit(images.depths, w, h, "#0b151d");
    ctx.save();
    ctx.translate(w / 2, h / 2);
    ctx.scale(unit, unit);
    const center = intro ? -58 * p : -77;
    halo(0, center, 570, glow + "54");
    ctx.save();
    ctx.translate(0, center);
    if (p > 0) {
      ctx.save();
      ctx.globalAlpha *= p * .93;
      stamp(images.eclipse, 0, 0, (intro ? 590 : 550) * (.8 + .2 * p), -.23 + .28 * t);
      ctx.restore();
    }
    armillary(p, "#dab67cbe", t * 1.9, intro ? 197 : 186);
    for (let i = 0; i < 80; i++) {
      const a = i * 2.392 + t * .24;
      const r = (172 + i * 27 % 440) * (1.38 - p * .42);
      star(r * Math.cos(a), .71 * r * Math.sin(a), 1.5 + (i % 7) * .61, i % 2 ? "#ffc98f9c" : "#c2eee9a1");
    }
    if (intro) {
      for (let i = 0; i < 8; i++) {
        const a = i * tau / 8 + (t - .67) * 1.5 + .32;
        const r = 270 + (1 - p) * 123;
        const x = Math.cos(a) * r * 1.53;
        const y = Math.sin(a) * r * .76;
        const color = i % 2 ? "#8de1c7" : "#cee9d9";
        halo(x, y, 88, "#62ccbd42");
        stamp(tinted(i % 3 ? "fawn" : "wisp", color), x, y, (i % 2 ? 56 : 75) * p, a - Math.PI / 2);
      }
      // Keep the flower registered to the paper until the ink has covered it.
      stamp(images.seed, 0, 24 - 3 * p, 545 - 14 * p, .025 * Math.sin(t * 11) * (1 - p));
      star(0, -4 - 4 * p, 47 - 6 * p, "#fff5d5");
    } else {
      for (const side of [-1, 1]) {
        const x = side * (388 + 107 * (1 - p));
        ctx.save();
        ctx.globalAlpha *= .41 * p;
        stamp(tinted(side > 0 ? "stag" : "fawn", glow), x, 16, 183, side * .11, side < 0);
        ctx.restore();
        line(x * 1.62, 13, x * .87, 13, "#dbc59470");
        star(x * 1.47, 13, 9, "#e4bd7a");
      }
      const lift = ramp(t, .07, .46);
      ctx.globalAlpha *= lift;
      halo(0, 0, 214, "#edb37438");
      stamp(chapter.image, 0, -2 + (1 - lift) * 52, (251 + 11 * t) * (.7 + .3 * lift), -.06 * (1 - p));
    }
    ctx.restore();
    alignCaption(chapter.label, chapter.caption, intro ? 261 : 241, intro ? ramp(t, .57, .71) : ramp(t, .21, .46));
    ctx.restore();
  }

  // Match the cover's eclipse on the first frame, even when the dial overflows a phone.
  // The illuminated rim turns into the edge of a sheet of paper, then leaves the frame.
  function openEclipse(t, w, h, origin) {
    if (t >= .24) return;
    const { x, y, size } = origin;
    const travel = ramp(t, .052, .24);
    const cx = x + (w / 2 - x) * travel;
    const cy = y + (h / 2 - y) * travel;
    const end = Math.hypot(w*.5, h*.5) + size*.1;
    const radius = size * .322 + (end - size * .322) * travel;
    ctx.save();
    ctx.globalAlpha = ramp(t, 0, .057);
    stamp(images.eclipse, cx, cy, radius / .322, -.38 * travel);
    ctx.restore();
    ctx.beginPath();
    ctx.arc(cx, cy, radius * ramp(t, .04, .156), 0, tau);
    ctx.clip();
  }

  function draw(t, chapter) {
    const w = canvas.width, h = canvas.height;
    const intro = chapter.type === "intro";
    const quick = chapter.type === "return";
    const unit = Math.min(w / (w < h ? 865 : 1220), h / 888);
    ctx.clearRect(0, 0, w, h);
    ctx.save();
    if (quick) {
      ctx.globalAlpha = ramp(t, 0, .45) * (1 - ramp(t, .47, 1));
      fit(images.depths, w, h, "#061014");
      ctx.translate(w / 2, h / 2);
      ctx.scale(unit, unit);
      armillary(.82, "#e6c187a1", t, 89);
      star(0, 0, 51, "#f9e3b2");
    } else if (intro) {
      openEclipse(t, w, h, chapter.origin || { x: w / 2, y: h * .44, size: Math.min(h * .94, w * .56) });
      const opening = ramp(t, .38, .692);
      if (opening < 1) seedOnPaper(t, w, h, unit);
      if (opening > 0) {
        ctx.globalAlpha *= 1 - ramp(t, .812, 1);
        cleft(opening, w, h);
        ctx.clip();
        constellation(t, w, h, unit, chapter);
      }
    } else {
      ctx.globalAlpha = ramp(t, 0, .23) * (1 - ramp(t, .71, 1));
      constellation(t, w, h, unit, chapter);
    }
    ctx.restore();
  }

  return { draw, textures: Object.values(images) };
}


// Changing the route only under an opaque frame prevents a flash of the next page.
// Cancellation also commits the requested destination, including on browser Back.
function createPassage(canvas, skip, reducedMotion) {
  const painter = createPassagePainter(canvas);
  let running = null;
  let frame = 0;

  function resize() {
    if (!running) return;
    const density = Math.min(window.devicePixelRatio || 1, 2, 1920 / Math.max(canvas.clientWidth, canvas.clientHeight));
    canvas.width = Math.round(canvas.clientWidth * density);
    canvas.height = Math.round(canvas.clientHeight * density);
    if (running.type === "intro" && !running.committed) {
      const dial = document.querySelector(".eclipse").getBoundingClientRect();
      running.origin = {
        x: (dial.left + dial.width / 2) * density,
        y: (dial.top + dial.height / 2) * density,
        size: dial.width * density,
      };
    }
  }

  function commit() {
    if (running && !running.committed) {
      running.committed = true;
      running.mount();
    }
  }

  function finish() {
    if (!running) return;
    cancelAnimationFrame(frame);
    commit();
    const done = running.done;
    running = null;
    canvas.hidden = skip.hidden = true;
    canvas.width = canvas.height = 1;
    done();
  }

  function paint(now) {
    if (running.start === undefined) running.start = now;
    const t = (now - running.start) / running.duration;
    if (t >= 1) return finish();
    painter.draw(t, running);
    if (t >= (running.type === "intro" ? .55 : .46)) commit();
    frame = requestAnimationFrame(paint);
  }

  function play(chapter, mount, done) {
    finish();
    if (document.hidden || reducedMotion.matches || chapter.type === "instant") {
      mount();
      done();
      return;
    }
    const duration = { intro: 3260, chapter: 1420, return: 540 }[chapter.type];
    running = { ...chapter, duration, mount, done };
    canvas.hidden = false;
    skip.hidden = chapter.type !== "intro";
    if (!skip.hidden) skip.focus({ preventScroll: true });
    resize();
    frame = requestAnimationFrame(paint);
  }

  window.addEventListener("resize", resize);
  document.addEventListener("visibilitychange", () => { if (document.hidden) finish(); });
  reducedMotion.addEventListener("change", finish);
  canvas.addEventListener("click", finish);
  skip.addEventListener("click", finish);
  return { play, finish, get active() { return Boolean(running); } };
}
