import en from "./locales/en.js";
import th from "./locales/th.js";

const LOCALES = { en, th };
const DEFAULT_LANGUAGE = "en";
const STORAGE_KEY = "gimanee-language";
const listeners = [];

export let language = readSavedLanguage();

function readSavedLanguage() {
  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    return Object.hasOwn(LOCALES, saved) ? saved : DEFAULT_LANGUAGE;
  } catch {
    return DEFAULT_LANGUAGE; // storage is blocked
  }
}

/** Look up a value such as "chat.send" in the current language. */
export function t(path) {
  return path.split(".").reduce((node, key) => node[key], LOCALES[language]);
}

/** Fill every translated element inside `root`. */
export function translate(root = document) {
  for (const el of root.querySelectorAll("[data-i18n]")) el.textContent = t(el.dataset.i18n);
  for (const el of root.querySelectorAll("[data-i18n-label]")) el.setAttribute("aria-label", t(el.dataset.i18nLabel));
  for (const el of root.querySelectorAll("[data-i18n-placeholder]")) el.placeholder = t(el.dataset.i18nPlaceholder);
}

/** Run `render` now and again after each language change. */
export function onLanguageChange(render) {
  listeners.push(render);
  render();
}

function setLanguage(next) {
  if (next === language) return;
  language = next;
  try {
    localStorage.setItem(STORAGE_KEY, next);
  } catch {
    // The choice just won't be remembered.
  }
  // Cross-fade the page where the browser supports it.
  if (document.startViewTransition) document.startViewTransition(applyLanguage);
  else applyLanguage();
}

function applyLanguage() {
  document.documentElement.lang = language;
  document.title = t("meta.title");
  for (const button of document.querySelectorAll("[data-language]")) {
    button.setAttribute("aria-pressed", button.dataset.language === language);
  }
  translate();
  for (const render of listeners) render();
}

export function setupLanguageSwitch() {
  for (const button of document.querySelectorAll("[data-language]")) {
    button.addEventListener("click", () => setLanguage(button.dataset.language));
  }
  applyLanguage();
}
