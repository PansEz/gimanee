/** Fade content in as it scrolls into view. Without this script nothing is hidden. */
function revealOnScroll() {
  const blocks = document.querySelectorAll(".guides-layout > *, .bmi .wrap > *, .emergency li, .about > *");
  const observer = new IntersectionObserver(
    (entries) => {
      for (const { isIntersecting, target } of entries) {
        if (!isIntersecting) continue;
        target.classList.add("revealed");
        observer.unobserve(target);
      }
    },
    { rootMargin: "0px 0px -8% 0px" },
  );
  for (const block of blocks) {
    block.classList.add("reveal");
    observer.observe(block);
  }
}

/** Underline the menu link of the section in the middle of the screen. */
function markCurrentSection() {
  const links = [...document.querySelectorAll(".site-nav a")];
  const observer = new IntersectionObserver(
    (entries) => {
      for (const { isIntersecting, target } of entries) {
        const link = links.find(({ hash }) => hash === `#${target.id}`);
        if (isIntersecting) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      }
    },
    { rootMargin: "-50% 0px -50% 0px" },
  );
  for (const { hash } of links) observer.observe(document.querySelector(hash));
}

export function setupScrollEffects() {
  revealOnScroll();
  markCurrentSection();
}
