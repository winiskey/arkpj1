"use strict";

const select = (selector) => document.querySelector(selector);
const sample = select("#test");
const size = select("#size");
const slider = select(".slider input");
const fit = window.matchMedia("(max-width: 620px)");

function refresh() {
  select(".overlay").style.setProperty("--position", slider.value + "%");
  sample.style.setProperty("--size", size.value + "px");
  select("output").value = size.value + " px";
  sample.classList.toggle("folia-initials", select("#initials").checked);
  sample.style.fontVariantLigatures = select("#pairs").checked ? "normal" : "none";
}

function reset() {
  select("#pairs").checked = select("#initials").checked = true;
  sample.value = sample.defaultValue;
  size.value = fit.matches ? 30 : 58;
  refresh();
}

select(".comparison").open = false;
select("#reset").addEventListener("click", reset);
for (const control of document.querySelectorAll("input")) control.addEventListener("input", refresh);
reset();
Promise.all([
  document.fonts.load('70px "Jingchu Seal"', "荆楚歌贰"),
  document.fonts.load('48px "Blackflow Folia"', "Jingchu Song"),
]).then(([seal, latin]) => {
  if (!seal.length || !latin.length) throw new Error("Fonts not registered");
  select("#status").textContent = "两套网页字体已载入";
}).catch(() => {
  select("#status").textContent = "字体载入失败，请确认已完整解压字体包。";
});
