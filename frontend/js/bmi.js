import { el } from "./dom.js";
import { onLanguageChange, t } from "./i18n.js";

// Asia-Pacific cut-offs for adults. `below` is exclusive.
const LEVELS = [
  { id: "under", below: 18.5, range: "< 18.5" },
  { id: "normal", below: 23, range: "18.5–22.9" },
  { id: "over", below: 25, range: "23.0–24.9" },
  { id: "obese1", below: 30, range: "25.0–29.9" },
  { id: "obese2", below: Infinity, range: "≥ 30.0" },
];

const form = document.getElementById("bmi-form");
const errorText = document.getElementById("bmi-error");
const output = document.getElementById("bmi-output");
const scale = document.getElementById("bmi-scale");

let bmi = null;
let invalid = false;

const between = (value, min, max) => value >= min && value <= max;

function render() {
  // Classify the rounded value, so the label always agrees with the number shown.
  const level = bmi === null ? null : LEVELS.find(({ below }) => bmi < below);

  errorText.textContent = invalid ? t("bmi.invalid") : "";
  output.replaceChildren(
    ...(level
      ? [
          el("span", {}, t("bmi.result")),
          el("strong", {}, bmi.toFixed(1)),
          el("span", { className: "bmi-level" }, t(`bmi.levels.${level.id}`)),
        ]
      : []),
  );
  scale.replaceChildren(
    ...LEVELS.map(({ id, range }) => {
      const item = el("li", {}, el("span", {}, t(`bmi.levels.${id}`)), el("span", {}, range));
      if (id === level?.id) item.setAttribute("aria-current", "true");
      return item;
    }),
  );
}

export function setupBmi() {
  onLanguageChange(render);
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const weight = form.weight.valueAsNumber;
    const height = form.height.valueAsNumber;
    invalid = !between(weight, 20, 300) || !between(height, 100, 250);
    bmi = invalid ? null : Math.round((weight / (height / 100) ** 2) * 10) / 10;
    render();
  });
}
