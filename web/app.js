// Demo de triaje: bandeja ficticia, borradores, cola de aprobación. NADA se envía: no hay servidor de correo.
// El estado (aprobado/editado/rechazado) vive solo en este navegador (localStorage).
(function () {
  "use strict";
  var L = document.documentElement.lang === "es" ? "es" : "en";
  var T = {
    es: { all: "Todos", ventas: "Ventas", soporte: "Soporte", facturacion: "Facturación", spam: "Spam", urgente: "Urgente", incierto: "Incierto",
      pending: "pendiente", approved: "aprobado", rejected: "rechazado", sent: "enviado (simulado)", conf: "confianza",
      draft: "Borrador de respuesta (puedes editarlo)", source: "Fuente citada", approve: "Aprobar", save: "Guardar edición", reject: "Rechazar",
      noDraft: { spam: "Spam: no se responde. Confirma para archivarlo.", incierto: "El sistema no está seguro: este correo lo atiende una persona, sin borrador." },
      archive: "Confirmar spam", fields: "Datos detectados", none: "Elige un correo de la lista.", reviewer: "Revisor demo",
      sAppr: "Aprobado. Quedó en la cola de salida; en esta demo no se envía nada.", sSaved: "Edición guardada. Debe aprobarse de nuevo.", sRej: "Rechazado. No se enviará.",
      sArch: "Marcado como spam.", queue: "Cola", decided: "revisados", pendingN: "pendientes", urgentN: "urgentes sin revisar", sendAll: "Enviar aprobados (simulado)",
      sentMsg: function (n) { return n + " correos aprobados pasaron a «enviado (simulado)». En una instalación real saldrían por Gmail o Microsoft 365."; },
      notif: function (n) { return "Aviso por Telegram (simulado): «" + n + " correos urgentes esperan tu aprobación»."; }, reset: "Reiniciar demo",
      list: "Correos" },
    en: { all: "All", ventas: "Sales", soporte: "Support", facturacion: "Billing", spam: "Spam", urgente: "Urgent", incierto: "Uncertain",
      pending: "pending", approved: "approved", rejected: "rejected", sent: "sent (simulated)", conf: "confidence",
      draft: "Draft reply (you can edit it)", source: "Cited source", approve: "Approve", save: "Save edit", reject: "Reject",
      noDraft: { spam: "Spam: no reply. Confirm to archive it.", incierto: "The system is not sure: a person handles this email, with no draft." },
      archive: "Confirm spam", fields: "Detected fields", none: "Pick an email from the list.", reviewer: "Demo reviewer",
      sAppr: "Approved. It is in the outbox queue; this demo sends nothing.", sSaved: "Edit saved. It needs approval again.", sRej: "Rejected. It will not be sent.",
      sArch: "Marked as spam.", queue: "Queue", decided: "reviewed", pendingN: "pending", urgentN: "urgent not reviewed", sendAll: "Send approved (simulated)",
      sentMsg: function (n) { return n + " approved emails moved to \"sent (simulated)\". In a real install they would go out through Gmail or Microsoft 365."; },
      notif: function (n) { return "Telegram alert (simulated): \"" + n + " urgent emails are waiting for your approval\"."; }, reset: "Reset demo",
      list: "Emails" }
  }[L];
  var ORDER = ["all", "urgente", "ventas", "soporte", "facturacion", "spam", "incierto"];
  var KEY = "pp16-state-v1";
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { state = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function st(m) { return state[m.id] || { status: "pending", body: m.draft ? m.draft.body : "" }; }
  function hash(s) { var h = 0; for (var i = 0; i < s.length; i++) { h = (h * 31 + s.charCodeAt(i)) | 0; } return h; }

  var el = function (tag, attrs, text) { var n = document.createElement(tag); if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); }); if (text != null) n.textContent = text; return n; };
  var root = document.getElementById("app");
  var data = null, filter = "all", current = null;

  fetch(root.getAttribute("data-src")).then(function (r) { return r.json(); }).then(function (d) { data = d; render(); });

  function counts() {
    var c = { all: data.emails.length };
    data.emails.forEach(function (m) { c[m.category] = (c[m.category] || 0) + 1; });
    return c;
  }

  function render() {
    root.textContent = "";
    var c = counts();
    // Panel de cola
    var decided = 0, pending = 0, urg = 0;
    data.emails.forEach(function (m) { var s = st(m).status; if (s === "pending") { pending++; if (m.category === "urgente") urg++; } else decided++; });
    var panel = el("div", { "class": "panel", role: "region", "aria-label": T.queue });
    [[decided, T.decided], [pending, T.pendingN], [urg, T.urgentN]].forEach(function (x) { var d = el("div", { "class": "stat" }); d.appendChild(el("b", null, String(x[0]))); d.appendChild(document.createTextNode(x[1])); panel.appendChild(d); });
    var sendBtn = el("button", { type: "button", "class": "btn" }, T.sendAll);
    sendBtn.addEventListener("click", function () {
      var n = 0; data.emails.forEach(function (m) { var s = st(m); if (s.status === "approved" && s.hash === hash(s.body)) { s.status = "sent"; state[m.id] = s; n++; } });
      save(); render(); announce(T.sentMsg(n));
    });
    var resetBtn = el("button", { type: "button", "class": "btn ghost" }, T.reset);
    resetBtn.addEventListener("click", function () { state = {}; save(); current = null; render(); });
    var btnWrap = el("div", { "class": "btns" }); btnWrap.appendChild(sendBtn); btnWrap.appendChild(resetBtn); panel.appendChild(btnWrap);
    root.appendChild(panel);
    root.appendChild(el("p", { "class": "notice" }, T.notif(urg)));

    var app = el("div", { "class": "app" });
    // Filtros
    var nav = el("div", { "class": "filters", role: "group", "aria-label": "Filter" });
    ORDER.forEach(function (k) {
      var b = el("button", { type: "button", "aria-pressed": String(filter === k) });
      b.appendChild(el("span", null, T[k])); b.appendChild(el("span", { "class": "count" }, String(c[k] || 0)));
      b.addEventListener("click", function () { filter = k; render(); var f = root.querySelector(".filters button[aria-pressed='true']"); if (f) f.focus(); });
      nav.appendChild(b);
    });
    app.appendChild(nav);
    // Lista
    var wrap = el("div"); wrap.appendChild(el("h2", { "class": "visually-hidden", id: "list-h" }, T.list));
    var ul = el("ul", { "class": "list", "aria-labelledby": "list-h" });
    data.emails.filter(function (m) { return filter === "all" || m.category === filter; }).forEach(function (m) {
      var li = el("li"), b = el("button", { type: "button", "aria-current": String(current === m.id) });
      var from = el("span", { "class": "from" }); from.appendChild(el("span", null, m.sender)); from.appendChild(el("span", { "class": "cat cat-" + m.category }, T[m.category]));
      b.appendChild(from); b.appendChild(el("span", { "class": "subj" }, m.subject)); b.appendChild(el("span", { "class": "state" }, T[st(m).status]));
      b.addEventListener("click", function () { current = m.id; render(); var d = document.getElementById("detail-h"); if (d) d.focus(); });
      li.appendChild(b); ul.appendChild(li);
    });
    wrap.appendChild(ul); app.appendChild(wrap);
    // Detalle
    var det = el("div", { "class": "detail" });
    var m = data.emails.filter(function (x) { return x.id === current; })[0];
    if (!m) { det.appendChild(el("p", { "class": "empty" }, T.none)); }
    else detail(det, m);
    app.appendChild(det);
    root.appendChild(app);
    var live = el("p", { "class": "visually-hidden", id: "live", role: "status" }); root.appendChild(live);
  }

  function announce(msg) { var s = document.getElementById("status") || document.getElementById("live"); if (s) s.textContent = msg; }

  function detail(det, m) {
    var s = st(m);
    det.appendChild(el("h2", { id: "detail-h", tabindex: "-1" }, m.subject));
    var meta = el("p", { "class": "meta" });
    meta.appendChild(el("span", { "class": "cat cat-" + m.category }, T[m.category]));
    meta.appendChild(el("span", null, T.conf + " " + Math.round(m.confidence * 100) + "%"));
    meta.appendChild(el("span", null, m.sender + " <" + m.sender_email + ">"));
    meta.appendChild(el("span", { lang: m.lang }, m.lang.toUpperCase()));
    det.appendChild(meta);
    det.appendChild(el("div", { "class": "original", lang: m.lang }, m.body));
    var keys = Object.keys(m.extracted || {});
    if (keys.length) {
      det.appendChild(el("h3", null, T.fields));
      var ul = el("ul", { "class": "fields" });
      var KN = L === "es" ? { property_ref: "referencia", invoice: "factura", amount: "monto", phone: "teléfono", when: "cuándo" }
                          : { property_ref: "listing", invoice: "invoice", amount: "amount", phone: "phone", when: "when" };
      keys.forEach(function (k) { m.extracted[k].forEach(function (v) { ul.appendChild(el("li", null, (KN[k] || k) + ": " + v)); }); });
      det.appendChild(ul);
    }
    var btns = el("div", { "class": "btns" });
    if (m.draft) {
      det.appendChild(el("label", { "class": "lbl", "for": "draft" }, T.draft));
      var ta = el("textarea", { id: "draft", lang: m.lang }); ta.value = s.body; det.appendChild(ta);
      m.draft.citations.forEach(function (ci) {
        det.appendChild(el("h3", null, T.source + ": " + ci.id + " · " + ci.title));
        det.appendChild(el("blockquote", { lang: m.lang }, ci.quote));
      });
      var a = el("button", { type: "button", "class": "btn approve" }, T.approve);
      a.addEventListener("click", function () { s.body = ta.value; s.status = "approved"; s.hash = hash(s.body); s.by = T.reviewer; state[m.id] = s; save(); render(); announce(T.sAppr); });
      var e = el("button", { type: "button", "class": "btn ghost" }, T.save);
      e.addEventListener("click", function () { s.body = ta.value; s.status = "pending"; s.hash = null; state[m.id] = s; save(); render(); announce(T.sSaved); });
      var r = el("button", { type: "button", "class": "btn reject" }, T.reject);
      r.addEventListener("click", function () { s.status = "rejected"; s.hash = null; state[m.id] = s; save(); render(); announce(T.sRej); });
      btns.appendChild(a); btns.appendChild(e); btns.appendChild(r);
    } else {
      det.appendChild(el("p", { "class": "notice" }, T.noDraft[m.category] || T.noDraft.incierto));
      if (m.category === "spam") {
        var sp = el("button", { type: "button", "class": "btn ghost" }, T.archive);
        sp.addEventListener("click", function () { s.status = "rejected"; state[m.id] = s; save(); render(); announce(T.sArch); });
        btns.appendChild(sp);
      }
    }
    det.appendChild(btns);
    det.appendChild(el("p", { "class": "status", id: "status", role: "status" }, s.status !== "pending" ? T[s.status] : ""));
  }
})();
