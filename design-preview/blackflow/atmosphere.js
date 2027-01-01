"use strict";

// A single animation loop drives drifting lights and the shallow pointer parallax.
function lightForest(stage, canvas, reducedMotion, dialog) {
  const ctx = canvas.getContext("2d");
  const lights = Array.from({ length: 68 }, () => ({
    x: Math.random(),
    y: Math.random(),
    radius: .42 + Math.random() ** 2 * 1.65,
    speed: .006 + Math.random() * .011,
    phase: Math.random() * Math.PI * 2,
    hue: Math.random() < .61 ? "#ffe0a2" : "#c2fff0",
  }));
  let width, height, density;
  let frame = 0;
  let last = 0;
  let dx = 0, dy = 0, pointerX = 0, pointerY = 0;
  let paused = false;

  function resize() {
    width = stage.clientWidth;
    height = stage.clientHeight;
    density = Math.min(devicePixelRatio || 1, 1.65, 2280 / width);
    canvas.width = Math.round(width * density);
    canvas.height = Math.round(height * density);
    ctx.setTransform(density, 0, 0, density, 0, 0);
  }

  function paint(now) {
    frame = requestAnimationFrame(paint);
    if (now - last < 1000 / 35) return;
    last = now;
    const time = now / 1000;
    if (Math.abs(dx - pointerX) + Math.abs(dy - pointerY) > .12) {
      dx += (pointerX - dx) * .14;
      dy += (pointerY - dy) * .14;
      stage.style.setProperty("--dx", dx.toFixed(2) + "px");
      stage.style.setProperty("--dy", dy.toFixed(2) + "px");
    }
    ctx.clearRect(0, 0, width, height);
    const camp = stage.dataset.room === "camp";
    const count = Math.min(lights.length, 22 + Math.floor(width / 34));
    for (let i = 0; i < count; i++) {
      const mote = lights[i];
      const x = width * mote.x + 23 * Math.sin(time * .39 + mote.phase) + dx * mote.radius;
      const y = height * (1.1 - ((mote.y * 1.2 + time * mote.speed) % 1.2)) + dy;
      const brightness = .53 + .46 * Math.sin(time * (mote.speed * 95) + mote.phase);
      const r = mote.radius * (camp ? 1 : .79);
      ctx.fillStyle = mote.hue;
      for (const [factor, intensity] of [[5, .033], [2.4, .078], [1, .84]]) {
        ctx.globalAlpha = brightness * intensity;
        ctx.beginPath();
        ctx.arc(x, y, r * factor, 0, Math.PI * 2);
        ctx.fill();
      }
    }
  }

  function update() {
    if (paused || document.hidden || dialog.open || reducedMotion.matches || stage.dataset.room === "archive") {
      cancelAnimationFrame(frame);
      frame = 0;
      ctx.clearRect(0, 0, width, height);
      return;
    }
    if (!frame) frame = requestAnimationFrame(paint);
  }

  function resetPointer() {
    pointerX = pointerY = 0;
    stage.style.setProperty("--lit", "0");
    if (reducedMotion.matches) {
      dx = dy = 0;
      stage.style.setProperty("--dx", "0px");
      stage.style.setProperty("--dy", "0px");
    }
  }

  stage.addEventListener("pointermove", (event) => {
    if (event.pointerType === "touch" || paused || reducedMotion.matches || stage.dataset.room === "archive") return;
    pointerX = (event.clientX / width - .5) * Math.min(24, width * .032);
    pointerY = (event.clientY / height - .5) * Math.min(17, height * .028);
    if (stage.dataset.room === "camp") {
      stage.style.setProperty("--lit", "1");
      stage.style.setProperty("--light-x", event.clientX + "px");
      stage.style.setProperty("--light-y", event.clientY + "px");
    }
  }, { passive: true });
  stage.addEventListener("pointerleave", resetPointer);
  window.addEventListener("blur", resetPointer);
  window.addEventListener("resize", resize);
  document.addEventListener("visibilitychange", update);
  dialog.addEventListener("close", update);
  reducedMotion.addEventListener("change", () => { resetPointer(); update(); });
  resize();
  update();
  return {
    pause(value) {
      paused = value;
      resetPointer();
      update();
    },
  };
}

// Filtered noise, made locally after an explicit click. There is no music track.
function bindAmbience(button, feedback) {
  const Audio = window.AudioContext || window.webkitAudioContext;
  if (!Audio) {
    button.hidden = true;
    return;
  }
  let context, output, stopId;
  let enabled = false;

  function makeForest() {
    context = new Audio();
    output = context.createGain();
    output.gain.value = 0;
    output.connect(context.destination);
    const layer = (length, center, resonance, level, speed) => {
      const buffer = context.createBuffer(2, Math.ceil(length * context.sampleRate), context.sampleRate);
      for (let channel = 0; channel < 2; channel++) {
        const samples = buffer.getChannelData(channel);
        for (let i = 0; i < samples.length; i++) samples[i] = Math.random() * 2 - 1;
      }
      const source = context.createBufferSource();
      source.buffer = buffer;
      source.loop = true;
      const air = context.createBiquadFilter();
      air.type = "bandpass";
      air.frequency.value = center;
      air.Q.value = resonance;
      const gain = context.createGain();
      gain.gain.value = level;
      const breeze = context.createOscillator();
      breeze.frequency.value = speed;
      const drift = context.createGain();
      drift.gain.value = level * .36;
      breeze.connect(drift).connect(gain.gain);
      source.connect(air).connect(gain).connect(output);
      source.start();
      breeze.start();
    };
    layer(5.3, 184, .8, .21, .113);
    layer(8.7, 708, 1.2, .067, .163);
    layer(3.2, 3840, 1.53, .016, .331);
  }

  function showState() {
    const title = enabled ? "关闭林间环境声" : "开启林间环境声";
    button.title = title;
    button.setAttribute("aria-label", title);
    button.setAttribute("aria-pressed", String(enabled));
    button.querySelector("use").setAttribute("href", enabled ? "#playing" : "#mute");
  }

  async function sync() {
    if (!context) return;
    clearTimeout(stopId);
    if (enabled && !document.hidden) {
      await context.resume();
      if (enabled && !document.hidden) output.gain.setTargetAtTime(.72, context.currentTime, .35);
    } else {
      output.gain.setTargetAtTime(0, context.currentTime, .08);
      stopId = setTimeout(() => {
        if (!enabled || document.hidden) context.suspend().catch(() => {});
      }, 470);
    }
  }

  function handleError() {
    enabled = false;
    showState();
    feedback.textContent = "暂时无法播放环境声";
    setTimeout(() => { feedback.textContent = ""; }, 2400);
  }

  button.addEventListener("click", async () => {
    try {
      if (!context) makeForest();
      enabled = !enabled;
      showState();
      await sync();
    } catch {
      handleError();
    }
  });
  document.addEventListener("visibilitychange", () => sync().catch(handleError));
}
