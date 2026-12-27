/* Sentinel mobile nav — canonical mechanics (Dec 27, 2026).
   Reconciled from the live EmDash layout script (Dec 1, 2026) into the repo
   so preview/production share one implementation. Wires the .nav-toggle
   button in the site header (injects one if a page lacks it), toggles
   .nav-open on the header/nav container, keeps aria-expanded in sync,
   closes on link click, Escape (focus returns to the button), and when
   the viewport grows past the 880px breakpoint. No-ops without a nav. */
(function () {
  "use strict";
  var container = document.querySelector(".site-header, nav.site-nav, header.topbar, header");
  if (!container) return;
  var panel = container.querySelector(".nav-links") ||
              container.querySelector("nav") ||
              (container.matches("nav.site-nav") ? container.querySelector(".nav-links") : null);
  if (!panel) return;
  if (!panel.id) panel.id = "primary-nav";
  var btn = container.querySelector(".nav-toggle");
  if (!btn) {
    btn = document.createElement("button");
    btn.type = "button";
    btn.className = "nav-toggle";
    btn.setAttribute("aria-label", "Menu");
    btn.innerHTML = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
    panel.parentNode.insertBefore(btn, panel);
  }
  btn.setAttribute("aria-expanded", "false");
  btn.setAttribute("aria-controls", panel.id);
  if (!btn.getAttribute("aria-label")) btn.setAttribute("aria-label", "Menu");
  function setOpen(open) {
    container.classList.toggle("nav-open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
  }
  btn.addEventListener("click", function () {
    setOpen(!container.classList.contains("nav-open"));
  });
  panel.addEventListener("click", function (e) {
    if (e.target.closest("a")) setOpen(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && container.classList.contains("nav-open")) {
      setOpen(false);
      btn.focus();
    }
  });
  window.addEventListener("resize", function () {
    if (window.innerWidth > 880) setOpen(false);
  });
})();
