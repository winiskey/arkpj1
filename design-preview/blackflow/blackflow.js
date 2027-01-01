"use strict";

const one = (selector) => document.querySelector(selector);
// A broken font URL should still leave a readable, correctly sized tournament name.
document.fonts?.load('1em "Jingchu Seal"', "荆楚歌贰").then((faces) => {
  if (faces.length) document.documentElement.classList.remove("no-seal");
}).catch(() => {});
// Never expose the transcription keys if a decorative face fails to load.
for (const [family, flag] of [["Voynich 123", "has-voynich"], ["Fairfax V101 HD", "has-fairfax"]]) {
  document.fonts?.load('20px "' + family + '"', "fa19s").then((faces) => {
    if (faces.length) document.documentElement.classList.add(flag);
  }).catch(() => {});
}
const world = one("#world");
const directory = one("#directory");
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const stops = [...document.querySelectorAll(".stop")];
const entries = {
  lobby: {
    layout: "broadcast",
    color: "#7c99cd",
    title: "直播筹备中",
    text: "开赛后，在这里观看比赛，查看当场对阵和比分。",
    details: [["直播信号", "尚未接入"], ["本场对阵", "待公布"]],
    next: "schedule",
  },
  news: {
    layout: "note",
    color: "#c99256",
    title: "第三届荆楚歌",
    text: "本届湖北高校集成战略赛事以「沉沦者的黑流树海」为主题。赛程和队伍名单将陆续公布。",
    details: [["赛事进度", "筹备中"], ["赛程安排", "待公布"]],
    next: "rules",
  },
  rules: {
    layout: "book",
    color: "#b6614b",
    title: "本届赛制待公布",
    text: "第三届将采用新的计分规则。正式手册发布后，可在此查阅赛制与计分说明。",
    details: [["比赛流程", "待公布"], ["计分规则", "待公布"]],
    next: "teams",
  },
  schedule: {
    layout: "note",
    color: "#439c94",
    title: "赛程待公布",
    text: "赛程确认后，可在这里查看各场比赛的时间、对阵队伍和观赛入口。",
    details: [["开赛时间", "待定"], ["对阵安排", "待公布"]],
    next: "lobby",
  },
  teams: {
    layout: "note",
    color: "#b1495d",
    title: "参赛名单待公布",
    text: "名单确认后，可在这里查阅各支高校战队的阵容和选手信息。",
    details: [["战队名单", "待公布"], ["选手档案", "待公布"]],
    next: "schedule",
  },
  history: {
    layout: "broadcast",
    color: "#9974bc",
    title: "荆楚歌贰",
    text: "第二届比赛已落幕。往届成绩与本届分开记录，原计分规则仅用于回顾。",
    details: [["比赛状态", "已完赛"], ["往届资料", "暂未接入"]],
    next: "news",
  },
};

// Build the index and the secondary navigation from the same six map links.
for (const [index, stop] of stops.entries()) {
  const key = stop.hash.slice(1);
  const label = stop.getAttribute("aria-label");
  const entry = entries[key];
  entry.number = String(index + 1).padStart(2, "0");
  entry.label = label;
  entry.english = stop.querySelector("small").textContent;
  entry.image = stop.querySelector("img");
  for (const target of [".list", ".tabs"]) {
    const link = document.createElement("a");
    link.href = stop.hash;
    link.textContent = label;
    if (target === ".list") {
      const icon = document.createElement("img");
      icon.src = entry.image.src;
      icon.alt = "";
      link.prepend(icon);
    }
    one(target).append(link);
  }
}

const record = one(".record");
const turnPage = one(".turn-page");

function showIllustration(visible) {
  record.toggleAttribute("data-illustrated", visible);
  turnPage.querySelector("span").textContent = visible ? "返回正文" : "翻看植物图谱";
}

turnPage.addEventListener("click", () => {
  const reveal = !record.hasAttribute("data-illustrated");
  showIllustration(reveal);
  if (reducedMotion.matches) return;
  record.animate([
    { transform: "perspective(900px) rotateY(" + (reveal ? 27 : -27) + "deg)", filter: "brightness(.56)" },
    { transform: "perspective(900px) rotateY(0deg)", filter: "brightness(1)" },
  ], { duration: 355, easing: "ease-out" });
});

function displayEntry(key) {
  const entry = entries[key];
  showIllustration(false);
  one("#record-title").textContent = entry.label;
  one("#specimen").src = entry.layout === "broadcast" ? "art/stag.webp" : entry.image.src;
  one(".portrait span").textContent = entry.layout === "broadcast" ? "Jingchu Song" : entry.english;
  one(".kicker span").textContent = entry.number;
  one(".kicker i").textContent = entry.english;
  const heading = one(".signal h3");
  heading.classList.toggle("jingchu-mark", key === "history");
  heading.textContent = entry.title;
  one(".copy").textContent = entry.text;
  const description = one(".signal dl");
  description.replaceChildren();
  for (const [label, value] of entry.details) {
    const term = document.createElement("dt");
    const detail = document.createElement("dd");
    term.textContent = label;
    detail.textContent = value;
    description.append(term, detail);
  }
  one(".continue").href = "#" + entry.next;
  one(".continue span").textContent = "查看" + entries[entry.next].label;
  for (const tab of document.querySelectorAll(".tabs a")) {
    tab.hidden = tab.hash === "#" + key;
  }
  one(".glass").scrollTop = 0;
  one(".archive").scrollTop = 0;
}

const passage = createPassage(one(".veil"), one(".skip"), reducedMotion);
const atmosphere = lightForest(world, one("#spores"), reducedMotion, directory);
bindAmbience(one("#ambience"), one(".feedback"));

let current = "";
let watchedIntro = false;
const siteTitle = document.title;

function navigate() {
  passage.finish();
  const hash = location.hash.slice(1);
  const key = hash === "camp" || Object.hasOwn(entries, hash) ? hash : "cover";
  if (directory.open) directory.close();
  if (key === current) return;

  const room = Object.hasOwn(entries, key) ? "archive" : key;
  const previous = world.dataset.room;
  const from = current;
  const entry = entries[key];
  const target = room === "camp" && previous === "archive" ? one(".stop." + from) :
    room === "cover" && previous === "camp" ? one(".enter") : one("." + room);
  let chapter = { type: "instant" };
  if (from && previous !== room) {
    if (room === "camp" && previous === "cover" && !watchedIntro) {
      chapter = { type: "intro", label: "树海营地", caption: "Jingchu Song III" };
      watchedIntro = true;
    } else if (room === "archive") {
      chapter = { type: "chapter", ...entry, caption: entry.number + "  ·  " + entry.english };
    } else {
      chapter.type = "return";
    }
  }

  const scenes = world.querySelectorAll(".scene");
  for (const scene of scenes) scene.inert = true;
  one(".corner").inert = true;
  atmosphere.pause(true);
  passage.play(chapter, () => {
    world.dataset.room = room;
    world.dataset.entry = key;
    world.dataset.layout = entry?.layout || "";
    if (room === "archive") displayEntry(key);
    for (const link of directory.querySelectorAll("a")) {
      if (link.hash === "#" + key) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    }
    document.title = room === "cover" ? siteTitle :
      (room === "camp" ? "树海营地" : entry.label) + " | " + siteTitle;
    current = key;
  }, () => {
    for (const scene of scenes) scene.inert = !scene.classList.contains(room);
    one(".corner").inert = false;
    atmosphere.pause(false);
    if (from) target.focus({ preventScroll: true });
    if (from && room === "archive" && !reducedMotion.matches) {
      const crt = entry.layout === "broadcast";
      one(".signal").animate([
        { opacity: .46, transform: crt ? "scaleY(.8)" : "translateY(9px)" },
        { opacity: 1, transform: "none" },
      ], { duration: 285, easing: "ease-out" });
    }
  });
}

one("#browse").addEventListener("click", () => {
  directory.showModal();
  directory.scrollTop = 0;
  atmosphere.pause(true);
});
directory.addEventListener("close", () => atmosphere.pause(passage.active));
one(".paper button").addEventListener("click", () => directory.close());
directory.addEventListener("click", (event) => {
  if (event.target === directory || event.target.closest("a")) directory.close();
});
window.addEventListener("keydown", (event) => {
  if (directory.open || event.defaultPrevented || event.repeat) return;
  if (passage.active && ["Escape", "Enter", " "].includes(event.key)) {
    event.preventDefault();
    passage.finish();
    return;
  }
  if (event.key === "Escape" && current !== "cover") {
    if (current === "rules" && record.hasAttribute("data-illustrated") && turnPage.offsetWidth) {
      showIllustration(false);
      return;
    }
    location.hash = current === "camp" ? "cover" : "camp";
  }
});
window.addEventListener("hashchange", navigate);
navigate();
