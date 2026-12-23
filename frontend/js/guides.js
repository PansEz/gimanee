import { el } from "./dom.js";
import { onLanguageChange, t } from "./i18n.js";

const list = document.getElementById("guide-list");
const article = document.getElementById("guide");

let current = "flu";

const bullets = (items) => el("ul", {}, ...items.map((item) => el("li", {}, item)));

function renderList() {
  list.replaceChildren(
    ...Object.entries(t("topics")).map(([id, topic]) => {
      const button = el("button", { type: "button" }, topic.name);
      button.dataset.topic = id;
      return button;
    }),
  );
  markCurrent();
}

function markCurrent() {
  for (const button of list.children) {
    button.setAttribute("aria-current", button.dataset.topic === current);
  }
}

function renderArticle() {
  const { name, summary, sections, doctor, source } = t(`topics.${current}`);
  article.replaceChildren(
    el("h3", {}, name),
    el("p", { className: "lead" }, summary),
    el(
      "div",
      { className: "guide-sections" },
      ...sections.map(({ title, items }) => el("section", {}, el("h4", {}, title), bullets(items))),
    ),
    el("section", { className: "see-doctor" }, el("h4", {}, t("guides.doctor")), bullets(doctor)),
    el(
      "p",
      { className: "small" },
      `${t("guides.source")} `,
      el("a", { href: source.url, target: "_blank", rel: "noopener", lang: "en" }, source.name),
    ),
  );
}

export function setupGuides() {
  onLanguageChange(() => {
    renderList();
    renderArticle();
  });
  list.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    current = button.dataset.topic;
    markCurrent();
    renderArticle();
  });
}
