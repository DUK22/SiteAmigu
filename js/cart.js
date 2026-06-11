/* =========================================================
   Carrinho — estado em localStorage, gaveta lateral,
   checkout por WhatsApp e instruções PIX.
   Depende de window.PRODUCTS (products.js) e window.SITE_CONFIG.
   ========================================================= */
(function () {
  "use strict";

  var KEY = "arwen_cart_v1";
  var CFG = window.SITE_CONFIG || {};
  var PRODUCTS = window.PRODUCTS || [];

  var BRL = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" });
  function money(n) { return BRL.format(n); }
  function byId(id) { for (var i = 0; i < PRODUCTS.length; i++) if (PRODUCTS[i].id === id) return PRODUCTS[i]; return null; }

  /* ---------- estado ---------- */
  function read() {
    try { return JSON.parse(localStorage.getItem(KEY)) || []; }
    catch (e) { return []; }
  }
  function write(items) {
    try { localStorage.setItem(KEY, JSON.stringify(items)); } catch (e) {}
    render();
  }
  function count() { return read().reduce(function (s, i) { return s + i.qty; }, 0); }
  function total() {
    return read().reduce(function (s, i) {
      var p = byId(i.id); return s + (p ? p.price * i.qty : 0);
    }, 0);
  }

  function add(id, qty) {
    qty = qty || 1;
    var items = read();
    var found = false;
    for (var i = 0; i < items.length; i++) {
      if (items[i].id === id) { items[i].qty += qty; found = true; break; }
    }
    if (!found) items.push({ id: id, qty: qty });
    write(items);
    var p = byId(id);
    toast((p ? p.name : "Item") + " adicionado ao carrinho", true);
    bumpBadge();
  }
  function setQty(id, qty) {
    var items = read();
    for (var i = 0; i < items.length; i++) {
      if (items[i].id === id) { items[i].qty = qty; if (qty <= 0) items.splice(i, 1); break; }
    }
    write(items);
  }
  function remove(id) {
    write(read().filter(function (i) { return i.id !== id; }));
  }

  /* ---------- badge ---------- */
  function bumpBadge() {
    var b = document.getElementById("cartCount");
    if (!b) return;
    b.classList.remove("bump"); void b.offsetWidth; b.classList.add("bump");
  }

  /* ---------- render ---------- */
  function render() {
    var c = count();
    document.querySelectorAll("#cartCount").forEach(function (b) {
      b.textContent = c;
      b.classList.toggle("is-visible", c > 0);
    });

    var wrap = document.getElementById("cartItems");
    if (!wrap) return;
    var items = read();

    if (!items.length) {
      wrap.innerHTML =
        '<div class="cart-empty">' +
        '<img src="img/yarn.svg" alt="" aria-hidden="true">' +
        "<h3>Seu carrinho está vazio</h3>" +
        "<p>Que tal escolher uma peça feita com muito carinho?</p>" +
        '<a class="btn btn--rose" href="amigurumis.html" style="margin-top:14px">Ver amigurumis</a>' +
        "</div>";
    } else {
      var html = "";
      items.forEach(function (it) {
        var p = byId(it.id);
        if (!p) return;
        html +=
          '<div class="cart-line" data-line="' + p.id + '">' +
            '<div class="cart-line__art"><img src="' + p.img + '" alt="' + esc(p.name) + '"></div>' +
            "<div>" +
              '<div class="cart-line__name">' + esc(p.name) + "</div>" +
              '<div class="cart-line__price">' + money(p.price) + " cada</div>" +
              '<div class="qty">' +
                '<button type="button" data-dec="' + p.id + '" aria-label="Diminuir">−</button>' +
                "<span>" + it.qty + "</span>" +
                '<button type="button" data-inc="' + p.id + '" aria-label="Aumentar">+</button>' +
              "</div>" +
              '<div><button class="cart-line__remove" type="button" data-rm="' + p.id + '">remover</button></div>' +
            "</div>" +
            '<div class="cart-line__sub">' + money(p.price * it.qty) + "</div>" +
          "</div>";
      });
      wrap.innerHTML = html;
    }

    var t = document.getElementById("cartTotal");
    if (t) t.textContent = money(total());
    var co = document.getElementById("cartCheckoutWrap");
    if (co) co.style.display = items.length ? "block" : "none";
  }

  /* ---------- gaveta ---------- */
  function openDrawer() {
    var d = document.getElementById("cartDrawer"), o = document.getElementById("cartOverlay");
    if (d) d.classList.add("is-open");
    if (o) o.classList.add("is-open");
    document.body.style.overflow = "hidden";
    if (d) d.setAttribute("aria-hidden", "false");
  }
  function closeDrawer() {
    var d = document.getElementById("cartDrawer"), o = document.getElementById("cartOverlay");
    if (d) d.classList.remove("is-open");
    if (o) o.classList.remove("is-open");
    document.body.style.overflow = "";
    if (d) d.setAttribute("aria-hidden", "true");
  }

  /* ---------- checkout ---------- */
  function waMessage() {
    var items = read();
    var lines = ["Olá, Arwen! 🧶 Gostaria de fazer um pedido pelo site:", ""];
    items.forEach(function (it) {
      var p = byId(it.id);
      if (p) lines.push("• " + it.qty + "x " + p.name + " — " + money(p.price * it.qty));
    });
    lines.push("");
    lines.push("Total: " + money(total()));
    lines.push("");
    lines.push("Forma de pagamento: PIX / combinar 💛");
    return lines.join("\n");
  }
  function checkoutWhatsApp() {
    if (!read().length) { toast("Seu carrinho está vazio"); return; }
    var num = (CFG.whatsapp || "").replace(/\D/g, "");
    var url = "https://wa.me/" + num + "?text=" + encodeURIComponent(waMessage());
    window.open(url, "_blank", "noopener");
  }
  function copyPix() {
    var key = CFG.pixKey || "";
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(key).then(function () { toast("Chave PIX copiada!", true); });
    } else {
      var t = document.createElement("textarea"); t.value = key; document.body.appendChild(t);
      t.select(); try { document.execCommand("copy"); toast("Chave PIX copiada!", true); } catch (e) {}
      document.body.removeChild(t);
    }
  }

  /* ---------- checkout Mercado Pago (cartão + PIX + boleto) ---------- */
  function checkoutMP(btn) {
    var items = read();
    if (!items.length) { toast("Seu carrinho está vazio"); return; }
    var url = ((CFG.mercadoPago && CFG.mercadoPago.backendUrl) || "").trim();
    if (!url) { toast("Pagamento online ainda não configurado — vamos pelo WhatsApp 💛"); checkoutWhatsApp(); return; }
    // Só id e quantidade: título e preço são resolvidos no servidor (api/precos.json).
    var payload = { items: items.map(function (i) {
      return { id: i.id, quantity: i.qty };
    }) };
    var span = btn && btn.querySelector("span");
    if (span) { btn.setAttribute("data-label", span.textContent); span.textContent = "Abrindo pagamento…"; }
    if (btn) { btn.classList.add("is-loading"); }
    fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        var go = data.init_point || data.url || data.sandbox_init_point;
        if (go) { window.location.href = go; } else { throw new Error(data.error || "resposta inválida"); }
      })
      .catch(function (e) {
        console.error("[arwen] MP", e);
        toast("Não consegui abrir o pagamento. Vamos pelo WhatsApp 💛");
        checkoutWhatsApp();
      })
      .finally(function () {
        if (btn) { btn.classList.remove("is-loading"); }
        if (span && btn.getAttribute("data-label")) { span.textContent = btn.getAttribute("data-label"); }
      });
  }

  /* ---------- toast ---------- */
  function toast(msg, ok) {
    var wrap = document.getElementById("toastWrap");
    if (!wrap) { return; }
    var el = document.createElement("div");
    el.className = "toast";
    el.setAttribute("role", "status");
    el.innerHTML = (ok
      ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
      : "") + "<span>" + esc(msg) + "</span>";
    wrap.appendChild(el);
    setTimeout(function () { el.remove(); }, 3100);
  }

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* ---------- eventos ---------- */
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-add]");
    if (t) { add(t.getAttribute("data-add")); return; }

    if (e.target.closest("[data-open-cart]")) { e.preventDefault(); openDrawer(); return; }
    if (e.target.closest("[data-close-cart]") || e.target.id === "cartOverlay") { closeDrawer(); return; }

    var inc = e.target.closest("[data-inc]");
    if (inc) { var id = inc.getAttribute("data-inc"); var c = findQty(id); setQty(id, c + 1); return; }
    var dec = e.target.closest("[data-dec]");
    if (dec) { var id2 = dec.getAttribute("data-dec"); var c2 = findQty(id2); setQty(id2, c2 - 1); return; }
    var rm = e.target.closest("[data-rm]");
    if (rm) { remove(rm.getAttribute("data-rm")); return; }

    if (e.target.closest("[data-checkout-mp]")) { checkoutMP(e.target.closest("[data-checkout-mp]")); return; }
    if (e.target.closest("[data-checkout-wa]")) { checkoutWhatsApp(); return; }
    if (e.target.closest("[data-copy-pix]")) { copyPix(); return; }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeDrawer();
  });

  function findQty(id) {
    var items = read();
    for (var i = 0; i < items.length; i++) if (items[i].id === id) return items[i].qty;
    return 0;
  }

  /* ---------- API pública (para o quick-view) ---------- */
  window.ArwenCart = { add: add, open: openDrawer, money: money, toast: toast, byId: byId, clear: function () { write([]); } };

  document.addEventListener("DOMContentLoaded", render);
})();
