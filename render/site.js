// Course site: theme switch, drawer, quick-jump highlight. The pages work without it.
(function () {
  var root = document.documentElement, nav = document.getElementById("nav-toggle");
  var btn = document.getElementById("theme-btn");
  if (btn) btn.addEventListener("click", function () {
    var dark = root.dataset.theme ? root.dataset.theme === "dark"
      : matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    try { localStorage.setItem("course-theme", root.dataset.theme); } catch (e) {}
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (nav) nav.checked = false;
    var a = document.activeElement;
    if (a && a.classList.contains("term")) a.blur();            // closes its hover note
  });
  document.addEventListener("click", function (e) {       // a tap elsewhere closes a note
    var a = document.activeElement;
    if (a && a.classList.contains("term") && !a.contains(e.target)) a.blur();
  });
  var side = document.querySelector(".sidebar");
  if (side) side.addEventListener("click", function (e) {
    if (e.target.closest("a") && nav) nav.checked = false;
  });
  var cur = document.querySelector(".toc .is-current");
  if (cur && cur.scrollIntoView) cur.scrollIntoView({ block: "center" });
  var box = document.querySelector(".jump-box");
  if (box && !matchMedia("(min-width: 1180px)").matches) box.open = false;
  var links = [].slice.call(document.querySelectorAll("#jump-list a"));
  if (!links.length || !("IntersectionObserver" in window)) return;
  var byId = {}, seen = {};
  links.forEach(function (a) { byId[a.hash.slice(1)] = a; });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { seen[en.target.id] = en.isIntersecting; });
    var first = links.filter(function (a) { return seen[a.hash.slice(1)]; })[0];
    if (!first) return;
    links.forEach(function (a) { a.classList.toggle("is-active", a === first); });
  }, { rootMargin: "-56px 0px -55% 0px" });
  Object.keys(byId).forEach(function (id) {
    var el = document.getElementById(id);
    if (el) io.observe(el);
  });
  if (box) box.addEventListener("click", function (e) {
    if (e.target.closest("a") && !matchMedia("(min-width: 1180px)").matches) box.open = false;
  });
})();
