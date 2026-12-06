// Anchor navigation also works when JavaScript is disabled.
const menuLinks = Array.from(document.querySelectorAll('nav a[href^="#"]'));
const sections = menuLinks.map(link => document.getElementById(link.hash.slice(1)));

function markSection() {
  const readingLine = window.innerHeight * 0.25;
  let current = sections[0];
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= readingLine) current = section;
  }
  // A short final section may be unable to reach the reading line.
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2) {
    current = sections[sections.length - 1];
  }
  for (const link of menuLinks) {
    if (link.hash === "#" + current.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}

let pending = false;
function onScroll() {
  if (pending) return;
  pending = true;
  requestAnimationFrame(() => {
    markSection();
    pending = false;
  });
}
window.addEventListener("scroll", onScroll, { passive: true });
window.addEventListener("resize", onScroll);
window.addEventListener("pageshow", markSection);
markSection();

