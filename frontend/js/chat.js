import { el } from "./dom.js";
import { language, onLanguageChange, t, translate } from "./i18n.js";

const log = document.getElementById("chat-log");
const form = document.getElementById("chat-form");
const input = document.getElementById("chat-input");
const examples = document.getElementById("examples");

let busy = false;

/**
 * `text` is shown as typed. `key` (a locale entry) and `reply` (the chatbot's
 * answer as { th, en }) follow the page language.
 */
function addMessage(kind, { text, key, reply }) {
  const body = el("p", { className: "message-text" });
  if (key) body.dataset.i18n = key;
  else if (reply) Object.assign(body.dataset, { replyTh: reply.th, replyEn: reply.en });
  else body.textContent = text;
  const message = el("div", { className: `message ${kind}` });
  if (kind !== "notice") {
    const sender = el("span", { className: "message-sender" });
    sender.dataset.i18n = kind === "user" ? "chat.you" : "chat.bot";
    message.append(sender);
  }
  message.append(body);
  translate(message);
  showReplies(message);
  log.append(message);
  log.scrollTo({ top: log.scrollHeight });
  return message;
}

function showReplies(root = log) {
  for (const body of root.querySelectorAll("[data-reply-th]")) {
    body.textContent = language === "th" ? body.dataset.replyTh : body.dataset.replyEn;
  }
}

async function requestReply(message) {
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    return await response.json();
  } catch {
    return { error: "offline" };
  }
}

async function ask(question) {
  if (busy || !question) return;
  busy = true;
  form.setAttribute("aria-busy", "true");

  addMessage("user", { text: question });
  const waiting = addMessage("bot waiting", { key: "chat.waiting" });
  const { reply, notice, error } = await requestReply(question);
  waiting.remove();

  if (notice) addMessage("notice", { key: `chat.notices.${notice}` });
  else if (reply) addMessage("bot", { reply });
  else addMessage("bot", { key: `chat.errors.${error ?? "server_error"}` });

  busy = false;
  form.removeAttribute("aria-busy");
}

function renderExamples() {
  examples.replaceChildren(
    ...t("examples").map((question) => {
      const button = el("button", { type: "button" }, question);
      button.addEventListener("click", () => ask(question));
      return el("li", {}, button);
    }),
  );
}

export function setupChat() {
  addMessage("bot", { key: "chat.welcome" });
  onLanguageChange(() => {
    renderExamples();
    showReplies();
  });
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (busy) return;
    const question = input.value.trim();
    input.value = "";
    ask(question);
  });

  fetch("/api/status")
    .then((response) => response.json())
    .then(({ chatbot }) => chatbot || addMessage("bot", { key: "chat.errors.model_unavailable" }))
    .catch(() => addMessage("bot", { key: "chat.errors.offline" }));
}
