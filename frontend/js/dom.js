/** Create an element: el("p", { className: "small" }, "text", childNode) */
export function el(tag, props = {}, ...children) {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}
