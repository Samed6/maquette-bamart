/* Site Bam'Art : menu mobile, diaporama, apparitions au défilement, réglages de config.js */
(function () {
  "use strict";
  var cfg = window.BAMART || {};
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.documentElement.classList.add("js");

  function get(path) {
    return path.split(".").reduce(function (o, k) { return o && o[k] !== undefined ? o[k] : undefined; }, cfg);
  }

  // 1. Textes repris de config.js : <span data-cfg="contact.email">
  document.querySelectorAll("[data-cfg]").forEach(function (el) {
    var v = get(el.getAttribute("data-cfg"));
    if (typeof v === "string" && v !== "") el.textContent = v;
  });

  // 2. Liens repris de config.js : data-href="mailto:{contact.email}"
  //    Si une valeur manque, le bouton passe en « Bientôt disponible ».
  document.querySelectorAll("[data-href]").forEach(function (el) {
    var missing = false;
    var url = el.getAttribute("data-href").replace(/\{([\w.-]+)\}/g, function (_, p) {
      var v = get(p);
      if (typeof v !== "string" || v === "") { missing = true; return ""; }
      return v;
    });
    if (missing) {
      el.classList.add("is-soon");
      el.setAttribute("aria-disabled", "true");
      el.removeAttribute("href");
      var soon = el.getAttribute("data-soon");
      var lbl = el.querySelector(".lbl");
      if (soon && lbl) lbl.textContent = soon;
      return;
    }
    el.setAttribute("href", url);
    if (el.hasAttribute("data-ext")) { el.target = "_blank"; el.rel = "noopener"; }
    if (el.hasAttribute("data-download")) el.setAttribute("download", "");
  });

  // 3. Affiche
  if (cfg.affiche) {
    document.querySelectorAll("[data-affiche]").forEach(function (box) {
      var im = new Image();
      im.src = cfg.affiche;
      im.alt = "Affiche officielle du festival Bam'Art 2027";
      im.loading = "lazy";
      box.innerHTML = "";
      box.appendChild(im);
      box.classList.add("has-img");
    });
  }

  // 4. Notes de travail
  if (cfg.notesDeTravail === false) {
    document.querySelectorAll("[data-dev]").forEach(function (n) { n.remove(); });
  }

  // 5. Année du pied de page
  document.querySelectorAll("[data-year]").forEach(function (y) { y.textContent = new Date().getFullYear(); });

  // 6. Menu mobile : se ferme sur un lien, la touche Échap ou un clic à côté
  var menu = document.querySelector(".menu-sm");
  if (menu) {
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) menu.open = false; });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); }
    });
    document.addEventListener("click", function (e) { if (menu.open && !menu.contains(e.target)) menu.open = false; });
    var sum = menu.querySelector("summary");
    menu.addEventListener("toggle", function () {
      sum.setAttribute("aria-label", menu.open ? "Fermer le menu" : "Ouvrir le menu");
    });
  }

  // 7. Diaporama de l'accueil : bouton pause (le défilement lui-même est en CSS)
  var mosaic = document.querySelector(".mosaic");
  var pauseBtn = document.querySelector(".slides-pause");
  if (mosaic && pauseBtn && !reduce) {
    pauseBtn.hidden = false;
    pauseBtn.addEventListener("click", function () {
      var paused = mosaic.classList.toggle("paused");
      pauseBtn.setAttribute("aria-pressed", paused ? "true" : "false");
      pauseBtn.textContent = paused ? "Lecture" : "Pause";
    });
  }

  // 8. Apparition douce des sections au défilement
  if (!reduce && "IntersectionObserver" in window) {
    var secs = Array.prototype.slice.call(document.querySelectorAll("main > section")).slice(1);
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    secs.forEach(function (s) {
      var r = s.getBoundingClientRect();
      if (r.top < window.innerHeight) return;
      s.classList.add("reveal");
      io.observe(s);
    });
  }

  // 9. Les boutons « Bientôt disponible » ne font rien
  document.addEventListener("click", function (e) {
    var a = e.target.closest(".is-soon");
    if (a) e.preventDefault();
  });
})();
