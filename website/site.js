"use strict";
const byId = (id) => document.getElementById(id);
const search = byId("search");
const code = byId("code");
const evidence = byId("evidence");
const evidenceSettings = new Set(["simulation", "physical"]);
const sort = byId("sort");
const toggle = byId("toggle");
const list = byId("papers");
const areas = [...document.querySelectorAll("button[data-area]")];
const years = [...document.querySelectorAll("button[data-year]")];
const resets = document.querySelectorAll(".reset");
const normalize = (s) =>
  s
    .toLowerCase()
    .normalize("NFKD")
    .replace(/[^\p{L}\p{N}]+/gu, " ")
    .trim();
const papers = [...list.children].map((node) => {
  const text = normalize(
    [
      node.dataset.search,
      ...[...node.querySelectorAll("[data-zh]")].map((el) => el.dataset.zh),
      ...[...node.querySelectorAll("h2, p, .tag, .links a")].map((el) => el.textContent),
    ].join(" "),
  );
  return {
    node,
    text,
    joined: text.replaceAll(" ", ""),
    title: node.querySelector("h2").textContent,
    year: node.querySelector("time").dateTime.slice(0, 4),
  };
});
const languageButton = byId("language");
const localizedText = [...document.querySelectorAll("[data-zh]")].map((el) => [el, el.textContent]);
const localizedLabels = [...document.querySelectorAll("[data-zh-label]")].map(
  (el) => [el, el.getAttribute("aria-label")],
);
let language = "en";
function savedLanguage() {
  try { return localStorage.getItem("rua-language"); } catch { return null; }
}
function setLanguage(value) {
  language = value === "zh" ? "zh" : "en";
  const chinese = language === "zh";
  document.documentElement.lang = chinese ? "zh-CN" : "en";
  document.title = chinese ? "论文检索 · Awesome RUA" : "Paper Explorer · Awesome RUA";
  for (const [node, english] of localizedText) {
    node.textContent = chinese ? node.dataset.zh : english;
    if (node.hasAttribute("data-summary")) node.lang = chinese ? "zh-CN" : "en";
  }
  for (const [node, english] of localizedLabels)
    node.setAttribute("aria-label", chinese ? node.dataset.zhLabel : english);
  languageButton.lang = chinese ? "en" : "zh-CN";
  languageButton.textContent = chinese ? "English" : "中文";
  languageButton.setAttribute("aria-label", chinese ? "Switch to English" : "切换到简体中文");
  showSearchHint();
}

let area = "",
  year = "",
  order = "new";

function render(updateUrl = true) {
  if (order !== sort.value) {
    order = sort.value;
    const items = papers.slice();
    if (order === "old") items.reverse();
    if (order === "title") items.sort((a, b) => a.title.localeCompare(b.title, "en"));
    list.replaceChildren(...items.map((p) => p.node));
  }
  const query = search.value
    .trim()
    .replace(
      /^(?:arxiv:\s*|https?:\/\/arxiv\.org\/(?:abs|pdf|html)\/)(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?$/i,
      "$1",
    );
  const terms = normalize(query).split(" ").filter(Boolean);
  const counts = new Map(areas.map((btn) => [btn.dataset.area, 0]));
  let hits = 0;
  for (const p of papers) {
    const { node } = p;
    const topic = node.dataset.area;
    const match =
      (!year || year === p.year) &&
      (!code.checked || node.dataset.code === "1") &&
      (!evidence.value || node.dataset.evidence.split(" ").includes(evidence.value)) &&
      terms.every((t) => p.text.includes(t) || (t.length >= 3 && p.joined.includes(t)));
    if (match) {
      counts.set("", counts.get("") + 1);
      counts.set(topic, counts.get(topic) + 1);
    }
    node.hidden = !match || (area !== "" && area !== topic);
    if (!node.hidden) hits++;
  }
  for (const btn of areas) {
    btn.setAttribute("aria-pressed", btn.dataset.area === area);
    btn.querySelector("small").textContent = counts.get(btn.dataset.area);
  }
  for (const btn of years) btn.setAttribute("aria-pressed", btn.dataset.year === year);
  byId("count").textContent = language === "zh" ? `${hits} 篇论文` : hits + (hits === 1 ? " paper" : " papers");
  document.querySelector(".empty").hidden = hits > 0;
  toggle.classList.toggle("filtered", Boolean(area || year || code.checked || evidence.value));
  for (const button of resets)
    button.disabled = !(search.value || area || year || code.checked || evidence.value || order !== "new");
  if (updateUrl) {
    const params = new URLSearchParams();
    const hasLanguage = new URLSearchParams(location.search).has("lang");
    if (language === "zh" || hasLanguage) params.set("lang", language);
    if (search.value.trim()) params.set("q", search.value.trim());
    if (area) params.set("area", area);
    if (year) params.set("year", year);
    if (code.checked) params.set("code", "1");
    if (evidence.value) params.set("evidence", evidence.value);
    if (order !== "new") params.set("sort", order);
    const url = new URL(location.href);
    url.search = params.toString();
    url.hash = "";
    history.replaceState(null, "", url);
  }
}

function restore() {
  const params = new URLSearchParams(location.search);
  const explicit = params.get("lang");
  setLanguage(["en", "zh"].includes(explicit) ? explicit : savedLanguage());
  search.value = params.get("q") || "";
  area = areas.some((b) => b.dataset.area === params.get("area")) ? params.get("area") : "";
  year = years.some((b) => b.dataset.year === params.get("year")) ? params.get("year") : "";
  code.checked = params.get("code") === "1";
  const setting = params.get("evidence");
  evidence.value = evidenceSettings.has(setting) ? setting : "";
  sort.value = ["title", "old"].includes(params.get("sort")) ? params.get("sort") : "new";
  render(false);
}

for (const btn of areas)
  btn.onclick = () => {
    area = btn.dataset.area;
    render();
  };
for (const btn of years)
  btn.onclick = () => {
    year = btn.dataset.year;
    render();
  };
for (const button of resets)
  button.onclick = () => {
    area = year = search.value = "";
    code.checked = false;
    evidence.value = "";
    sort.value = "new";
    render();
    search.focus();
  };
search.oninput = code.onchange = evidence.onchange = sort.onchange = () => render();
toggle.onclick = () => {
  const open = byId("filters").classList.toggle("open");
  toggle.setAttribute("aria-expanded", open);
  if (open) byId("filters").querySelector("[aria-pressed=true]").focus({ preventScroll: true });
};
document.addEventListener("keydown", (event) => {
  if (
    event.key === "/" &&
    !event.ctrlKey &&
    !event.metaKey &&
    !event.altKey &&
    event.target !== search
  ) {
    event.preventDefault();
    search.focus();
  }
  if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
    toggle.click();
    toggle.focus();
  }
});
window.addEventListener("popstate", restore);
languageButton.onclick = () => {
  setLanguage(language === "zh" ? "en" : "zh");
  try { localStorage.setItem("rua-language", language); } catch { /* URL still works */ }
  const url = new URL(location.href);
  url.searchParams.set("lang", language);
  history.replaceState(null, "", url);
  render(false);
};
const compact = matchMedia("(max-width: 520px)");
function showSearchHint() {
  search.placeholder = language === "zh"
    ? (compact.matches ? "搜索论文或 arXiv 编号" : "按标题、关键词或 arXiv 编号搜索")
    : compact.matches
    ? "Search papers or arXiv ID"
    : "Search by title, keyword, or arXiv ID";
}
compact.addEventListener("change", showSearchHint);
restore();
languageButton.hidden = false;
