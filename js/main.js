/* =========================================================
   Interações do site — menu, parallax do mouse, revelação
   no scroll, quick-view, cursor suave, formulário e
   preenchimento dos links de contato a partir do config.
   ========================================================= */
(function () {
  "use strict";
  var CFG = window.SITE_CONFIG || {};
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  document.addEventListener("DOMContentLoaded", function () {
    // revealOnScroll primeiro: se algo falhar depois, o conteúdo nunca fica invisível.
    var fns = [revealOnScroll, fillContactLinks, headerScroll, mobileMenu,
               mouseParallax, quickView, cursorDot, contactForm];
    fns.forEach(function (fn) { try { fn(); } catch (e) { console.error("[arwen]", e); } });
    var y = document.getElementById("year");
    if (y) y.textContent = new Date().getFullYear();
  });

  /* ---------- preenche links de contato (config.js) ---------- */
  function fillContactLinks() {
    var waNum = (CFG.whatsapp || "").replace(/\D/g, "");
    document.querySelectorAll(".js-wa").forEach(function (a) {
      var msg = a.getAttribute("data-msg") || "Olá, Arwen! Vim pelo site e gostaria de saber mais sobre as peças. 🧶";
      a.href = "https://wa.me/" + waNum + "?text=" + encodeURIComponent(msg);
      a.target = "_blank"; a.rel = "noopener";
    });
    document.querySelectorAll(".js-ig").forEach(function (a) {
      a.href = CFG.instagram || "#"; a.target = "_blank"; a.rel = "noopener";
    });
    document.querySelectorAll(".js-email").forEach(function (a) {
      a.href = "mailto:" + (CFG.email || "");
    });
    setText(".js-email-text", CFG.email);
    setText(".js-ig-text", CFG.instagramHandle);
    setText(".js-wa-text", formatPhone(CFG.whatsapp));
    setText(".js-pix-key", CFG.pixKey);
    setText(".js-pix-name", CFG.pixName);
    setText(".js-brand", CFG.brand);
  }
  function setText(sel, val) {
    if (val == null) return;
    document.querySelectorAll(sel).forEach(function (el) { el.textContent = val; });
  }
  function formatPhone(raw) {
    var d = (raw || "").replace(/\D/g, "");
    if (d.length >= 12) return "+" + d.slice(0, 2) + " (" + d.slice(2, 4) + ") " + d.slice(4, 9) + "-" + d.slice(9);
    return raw;
  }

  /* ---------- header com sombra ao rolar ---------- */
  function headerScroll() {
    var h = document.querySelector(".site-header");
    if (!h) return;
    var on = function () { h.classList.toggle("is-scrolled", window.scrollY > 8); };
    on(); window.addEventListener("scroll", on, { passive: true });
  }

  /* ---------- menu mobile ---------- */
  function mobileMenu() {
    var btn = document.querySelector(".nav-toggle");
    var menu = document.getElementById("menu");
    if (!btn || !menu) return;
    btn.addEventListener("click", function () {
      var open = menu.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    menu.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        menu.classList.remove("is-open");
        btn.setAttribute("aria-expanded", "false");
      });
    });
  }

  /* ---------- revelação no scroll ---------- */
  function revealOnScroll() {
    var els = document.querySelectorAll(".reveal");
    if (!els.length) return;
    if (reduced || !("IntersectionObserver" in window)) {
      els.forEach(function (el) { el.classList.add("is-visible"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    els.forEach(function (el) { io.observe(el); });
  }

  /* ---------- parallax ao mover o mouse ---------- */
  function mouseParallax() {
    if (reduced) return;
    var stage = document.querySelector("[data-parallax-scope]");
    if (!stage) return;
    var floats = stage.querySelectorAll(".float, [data-depth]");
    var tx = 0, ty = 0, cx = 0, cy = 0, raf = null;
    stage.addEventListener("mousemove", function (e) {
      var r = stage.getBoundingClientRect();
      tx = ((e.clientX - r.left) / r.width - 0.5) * 2;
      ty = ((e.clientY - r.top) / r.height - 0.5) * 2;
      if (!raf) raf = requestAnimationFrame(loop);
    });
    stage.addEventListener("mouseleave", function () { tx = 0; ty = 0; if (!raf) raf = requestAnimationFrame(loop); });
    function loop() {
      cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
      floats.forEach(function (f) {
        var d = parseFloat(f.getAttribute("data-depth") || "14");
        f.style.transform = "translate(" + (cx * d) + "px," + (cy * d) + "px)";
      });
      if (Math.abs(tx - cx) > 0.001 || Math.abs(ty - cy) > 0.001) { raf = requestAnimationFrame(loop); }
      else { raf = null; }
    }
  }

  /* ---------- quick-view (modal de produto) ---------- */
  function quickView() {
    var modal = document.getElementById("quickModal");
    if (!modal) return;
    var P = window.PRODUCTS || [];
    function find(id) { for (var i = 0; i < P.length; i++) if (P[i].id === id) return P[i]; return null; }
    var money = (window.ArwenCart && window.ArwenCart.money) || function (n) { return "R$ " + n.toFixed(2); };

    function open(id) {
      var p = find(id); if (!p) return;
      modal.querySelector("#qmArt").src = p.img;
      modal.querySelector("#qmArt").alt = p.name;
      modal.querySelector("#qmCat").textContent = p.catLabel || "";
      modal.querySelector("#qmName").textContent = p.name;
      modal.querySelector("#qmDesc").textContent = p.long || p.desc || "";
      modal.querySelector("#qmPrice").textContent = money(p.price);
      modal.querySelector("#qmAdd").setAttribute("data-add", p.id);
      modal.classList.add("is-open");
      modal.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
    }
    function close() {
      modal.classList.remove("is-open");
      modal.setAttribute("aria-hidden", "true");
      document.body.style.overflow = "";
    }
    document.addEventListener("click", function (e) {
      var q = e.target.closest("[data-quickview]");
      if (q) { e.preventDefault(); open(q.getAttribute("data-quickview")); return; }
      if (e.target.closest("[data-close-modal]") || e.target.classList.contains("modal__backdrop")) close();
      if (e.target.closest("#qmAdd")) { setTimeout(close, 150); }
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
  }

  /* ---------- cursor suave (desktop) ---------- */
  function cursorDot() {
    if (reduced || window.matchMedia("(hover: none)").matches) return;
    var dot = document.createElement("div");
    dot.className = "cursor-dot";
    document.body.appendChild(dot);
    var x = innerWidth / 2, y = innerHeight / 2, tx = x, ty = y;
    window.addEventListener("mousemove", function (e) { tx = e.clientX; ty = e.clientY; }, { passive: true });
    (function loop() {
      x += (tx - x) * 0.18; y += (ty - y) * 0.18;
      dot.style.transform = "translate(" + x + "px," + y + "px) translate(-50%,-50%)";
      requestAnimationFrame(loop);
    })();
    document.addEventListener("mouseover", function (e) {
      if (e.target.closest("a, button, .card, .cat-card, input, textarea, select"))
        dot.classList.add("is-hot");
    });
    document.addEventListener("mouseout", function (e) {
      if (e.target.closest("a, button, .card, .cat-card, input, textarea, select"))
        dot.classList.remove("is-hot");
    });
  }

  /* ---------- formulário de contato ---------- */
  function contactForm() {
    var form = document.getElementById("contactForm");
    if (!form) return;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var nome = (form.nome.value || "").trim();
      var assunto = (form.assunto && form.assunto.value) || "Contato pelo site";
      var msg = (form.mensagem.value || "").trim();
      if (!nome || !msg) { return; }
      var texto =
        "Olá, Arwen! Meu nome é " + nome + ".\n" +
        "Assunto: " + assunto + "\n\n" + msg;
      var waNum = (CFG.whatsapp || "").replace(/\D/g, "");
      window.open("https://wa.me/" + waNum + "?text=" + encodeURIComponent(texto), "_blank", "noopener");
    });
    var mailBtn = form.querySelector("[data-send-email]");
    if (mailBtn) {
      mailBtn.addEventListener("click", function () {
        var nome = (form.nome.value || "").trim();
        var assunto = (form.assunto && form.assunto.value) || "Contato pelo site";
        var msg = (form.mensagem.value || "").trim();
        var body = "Olá, Arwen!%0D%0A%0D%0AMeu nome é " + encodeURIComponent(nome) +
          ".%0D%0A%0D%0A" + encodeURIComponent(msg);
        window.location.href = "mailto:" + (CFG.email || "") +
          "?subject=" + encodeURIComponent(assunto) + "&body=" + body;
      });
    }
  }
})();
