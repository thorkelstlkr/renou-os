// Menú del móvil
const boto = document.querySelector(".menu-boto");
const menu = document.getElementById("menu");
boto.addEventListener("click", () => {
  const obert = menu.classList.toggle("obert");
  boto.setAttribute("aria-expanded", obert);
});
menu.querySelectorAll("a").forEach(a => a.addEventListener("click", () => {
  menu.classList.remove("obert"); boto.setAttribute("aria-expanded", false);
}));
