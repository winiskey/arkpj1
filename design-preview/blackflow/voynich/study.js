"use strict";

const root = document.documentElement;
const radios = [...document.querySelectorAll('input[name="face"]')];
const changeTitle = document.querySelector("#include-title");
const dialog = document.querySelector("dialog");
const input = document.querySelector("#typed");
const note = document.querySelector("#sample-note");
const missing = document.querySelector("#missing");
const samples = document.querySelectorAll(".example");
const scripts = [...document.querySelectorAll(".ring-script textPath")].map((line) => ({
  line,
  symbols: line.textContent,
}));
const opening = document.querySelector("#first-line").textContent;
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

function choose() {
  const face = radios.find((radio) => radio.checked).value;
  root.dataset.face = face;
  changeTitle.disabled = face === "folia";
  if (changeTitle.disabled) changeTitle.checked = false;
  document.querySelector(".frontispiece").classList.toggle("replace", changeTitle.checked);
  for (const { line, symbols } of scripts) {
    line.textContent = face === "voynich" || face === "fairfax" ? symbols : line.dataset.latin;
  }
}

function reveal() {
  choose();
  if (reducedMotion.matches) return;
  document.querySelector(".dial").animate(
    [{ opacity: .25, transform: "rotate(-1.7deg)" }, { opacity: 1, transform: "none" }],
    { duration: 320, easing: "ease-out" },
  );
}

function trial() {
  const value = input.value || input.defaultValue;
  for (const sample of samples) sample.textContent = value;
  note.textContent = value === opening
    ? "手稿第 1 叶正面首行的前四组符号，采用 Glenn Claston 的 V101 转写。"
    : "各行使用相同的输入。Voynich 123 和 Fairfax 会将字母显示为手稿符号。";
  // Limit the coverage promise to the shared, tested keyboard range.
  const untested = [...new Set([...value].filter((c) =>
    !/^[ -~]$/.test(c) || "\"')/0:;@O[]_`{}".includes(c)
  ))];
  missing.hidden = untested.length === 0;
  missing.textContent = missing.hidden ? "" : "内置字体中，以下字符可能使用系统字形　" + untested.join(" ");
}

// Keep the trial face in this document only. Its keyboard mapping is unknown,
// so the ring uses the same English copy as the original cover.
const fileInput = document.querySelector("#local-file");
const pickFile = document.querySelector("#pick-file");
const forgetFile = document.querySelector("#forget-file");
const fileStatus = document.querySelector("#file-status");
const filename = document.querySelector("#filename");
const localChoice = document.querySelector("#local-choice");
const localRow = document.querySelector("#local-row");
const localRadio = localChoice.querySelector("input");
let localFace;

function showLocal() {
  localRadio.checked = true;
  dialog.close();
  reveal();
}

function fitLocalFace() {
  const context = document.createElement("canvas").getContext("2d");
  context.font = '100px "Local Specimen"';
  const measure = (text) => context.measureText(text).width / 100;
  const widest = Math.max(...scripts.map(({ line }) => measure(line.dataset.latin)));
  // Cap the text arcs in 720-unit dial coordinates and the title as a fraction of the plate.
  root.style.setProperty("--local-ring", Math.min(24, 205 / widest) + "px");
  root.style.setProperty("--local-title", Math.min(.055, .47 / measure("Jingchu Song")));
}

function setLocalFace(face, name = "") {
  if (localFace) document.fonts.delete(localFace);
  localFace = face;
  if (face) document.fonts.add(face);
  filename.textContent = filename.title = name;
  for (const element of [localChoice, localRow, forgetFile]) element.hidden = !face;
  pickFile.textContent = face ? "更换字体" : "试用本地字体";
  fileStatus.textContent = "";
  if (face) {
    fitLocalFace();
    localRadio.checked = true;
  } else if (localRadio.checked) {
    document.querySelector('input[value="voynich"]').checked = true;
  }
  choose();
}

async function loadLocalFace() {
  const [file] = fileInput.files;
  if (!file) return;
  fileInput.value = "";
  if (!/\.(?:ttf|otf|woff2?)$/i.test(file.name) || !file.size || file.size > 20 * 1024 * 1024) {
    fileStatus.textContent = "请选择 20 MB 以内的 TTF、OTF、WOFF 或 WOFF2 文件。";
    return;
  }
  pickFile.disabled = forgetFile.disabled = true;
  fileStatus.textContent = "正在读取字体…";
  try {
    const face = new FontFace("Local Specimen", await file.arrayBuffer());
    await face.load();
    setLocalFace(face, file.name);
  } catch {
    fileStatus.textContent = "浏览器无法读取这份字体。请检查文件是否完整，或换一个版本。";
  } finally {
    pickFile.disabled = forgetFile.disabled = false;
  }
}

pickFile.addEventListener("click", () => fileInput.click());
fileInput.addEventListener("change", loadLocalFace);
forgetFile.addEventListener("click", () => {
  setLocalFace(null);
  pickFile.focus();
});
document.querySelector("#show-cover").addEventListener("click", showLocal);

for (const radio of radios) radio.addEventListener("change", reveal);
changeTitle.addEventListener("change", choose);
document.querySelector("#open-specimen").addEventListener("click", () => {
  trial();
  dialog.showModal();
  dialog.scrollTop = 0;
});
dialog.addEventListener("click", (event) => {
  if (event.target === dialog) dialog.close();
});
input.addEventListener("input", trial);
document.querySelector("#opening").addEventListener("click", () => {
  input.value = opening;
  trial();
});
document.querySelector("#reset").addEventListener("click", () => {
  input.value = input.defaultValue;
  trial();
});
choose();
trial();

const fonts = [
  ["Jingchu Seal", "荆楚歌"], ["Blackflow Folia", "Jingchu Song"],
  ["Voynich 123", opening], ["Fairfax V101 HD", opening],
];
Promise.all(fonts.map(async ([name, text]) => {
  const faces = await document.fonts.load('36px "' + name + '"', text);
  if (!faces.length) throw new Error(name);
  if (name === "Jingchu Seal") root.classList.remove("no-seal");
})).catch(() => {
  const feedback = document.querySelector(".warning");
  feedback.textContent = "部分字体未载入，请检查字体文件是否完整。";
  feedback.hidden = false;
});
