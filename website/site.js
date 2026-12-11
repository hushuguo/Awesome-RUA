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
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
const papers = [...list.children].map((node) => {
  const text = normalize(
    [
      node.dataset.search,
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
  byId("count").textContent = hits + (hits === 1 ? " paper" : " papers");
  document.querySelector(".empty").hidden = hits > 0;
  toggle.classList.toggle("filtered", Boolean(area || year || code.checked || evidence.value));
  for (const button of resets)
    button.disabled = !(search.value || area || year || code.checked || evidence.value || order !== "new");
  if (updateUrl) {
    const params = new URLSearchParams();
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
const compact = matchMedia("(max-width: 520px)");
function showSearchHint() {
  search.placeholder = compact.matches
    ? "Search papers or arXiv ID"
    : "Search by title, keyword, or arXiv ID";
}
compact.addEventListener("change", showSearchHint);
showSearchHint();
restore();
