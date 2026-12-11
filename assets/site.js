"use strict";
const menuButton = document.querySelector(".menu-toggle");
const menu = document.querySelector(".site-menu");
if (menuButton && menu) {
  document.documentElement.classList.add("js");
  menuButton.hidden = false;
  const closeMenu = () => {
    menuButton.setAttribute("aria-expanded", "false");
    menu.classList.remove("is-open");
  };
  menuButton.addEventListener("click", () => {
    const expanded = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!expanded));
    menu.classList.toggle("is-open", !expanded);
  });
  menu.addEventListener("keydown", (event) => {
    if (event.key === "Escape") { closeMenu(); menuButton.focus(); }
  });
  document.addEventListener("click", (event) => {
    if (!event.target.closest(".site-nav")) closeMenu();
  });
}
