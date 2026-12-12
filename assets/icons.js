/* Shared line icons (24px grid, stroke = currentColor). Replaces emoji in the UI with clean SVG icons.
   SSI.svg(name) -> svg string · SSI.iconize(rootElement) swaps known emoji in text nodes for icons. */
(function () {
  const P = {
    search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    user: '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5"/>',
    cart: '<path d="M3 4h2l2.3 11a2 2 0 0 0 2 1.6h7.6a2 2 0 0 0 2-1.5L21 8H6.2"/><circle cx="10" cy="20.5" r="1.2"/><circle cx="17" cy="20.5" r="1.2"/>',
    bag: '<path d="M5.5 7.5h13l1 13h-15z"/><path d="M9 10V7a3 3 0 0 1 6 0v3"/>',
    truck: '<path d="M2.5 6h11v10h-11z"/><path d="M13.5 9.5h4.2l3 3.2V16h-7.2"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17.2" cy="17.5" r="1.8"/>',
    box: '<path d="M3 7.5L12 3l9 4.5-9 4.5z"/><path d="M3 7.5v9L12 21l9-4.5v-9"/><path d="M12 12v9"/>',
    menu: '<path d="M4 6h16M4 12h16M4 18h16"/>',
    home: '<path d="M3 11l9-7 9 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5h4v5"/>',
    phone: '<path d="M5 3.5h3.5l2 5-2.3 1.4a11 11 0 0 0 5.9 5.9l1.4-2.3 5 2V19a2 2 0 0 1-2.2 2A17 17 0 0 1 3 5.7 2 2 0 0 1 5 3.5z"/>',
    chat: '<path d="M20.5 11.6a8.5 8.5 0 0 1-12.4 7.6L3.5 20.5l1.3-4.3a8.5 8.5 0 1 1 15.7-4.6z"/><path d="M9 10.5h6M9 13.5h4"/>',
    cash: '<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/>',
    check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    checkc: '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.2 9.5"/>',
    ret: '<path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',
    gift: '<rect x="3" y="8" width="18" height="4.5" rx="1"/><path d="M5 12.5V20h14v-7.5M12 8v12"/><path d="M12 8c-1-3-4.5-4.5-5.5-2.5S9 8 12 8zM12 8c1-3 4.5-4.5 5.5-2.5S15 8 12 8z"/>',
    shield: '<path d="M12 3l8 3v6c0 4.8-3.4 8-8 9-4.6-1-8-4.2-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-4.5"/>',
    heart: '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/>',
    bolt: '<path d="M13 2.5L4.5 14H11l-1 7.5L18.5 10H12z"/>',
    pin: '<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    mail: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
    flame: '<path d="M12 3c.8 3.8 5 5.4 5 10.3a5 5 0 0 1-10 0c0-2.3 1.2-3.6 2.3-4.6.1 2 .9 3.1 2 3.4-.5-3.4.2-6 .7-9.1z"/>',
    grid: '<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',
    eye: '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    refresh: '<path d="M20 11a8 8 0 0 0-14.6-4.5M4 3.5v4h4"/><path d="M4 13a8 8 0 0 0 14.6 4.5M20 20.5v-4h-4"/>',
    lock: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/>',
    card: '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M6.5 15h4"/>',
    ticket: '<path d="M3 8.5a2.5 2.5 0 0 0 0 5V17a1 1 0 0 0 1 1h16a1 1 0 0 0 1-1v-3.5a2.5 2.5 0 0 1 0-5V7a1 1 0 0 0-1-1H4a1 1 0 0 0-1 1z"/><path d="M14 6v12" stroke-dasharray="2 2"/>',
    trash: '<path d="M4 7h16M9.5 7V4.5h5V7M6 7l1 13h10l1-13M10 11v5.5M14 11v5.5"/>',
    book: '<path d="M4 4.5A1.5 1.5 0 0 1 5.5 3H20v15H5.5A1.5 1.5 0 0 0 4 19.5z"/><path d="M4 19.5A1.5 1.5 0 0 0 5.5 21H20"/>',
    leaf: '<path d="M5 19C5 10 11 4.5 20 4.5c0 9-5.5 15-14.5 15"/><path d="M5 19l7.5-7.5"/>',
    spark: '<path d="M12 3l2.3 6.7L21 12l-6.7 2.3L12 21l-2.3-6.7L3 12l6.7-2.3z"/>',
    gem: '<path d="M6.5 3.5h11l3.5 5.5-9 11.5L3 9z"/><path d="M3 9h18M9.5 3.5L8 9l4 11.5M14.5 3.5L16 9l-4 11.5"/>',
    hanger: '<path d="M10 6.5a2 2 0 1 1 3 1.7c-.6.4-1 .9-1 1.6V11"/><path d="M12 11l-9 6.5h18z"/>',
    chart: '<path d="M4 20V11M10 20V5M16 20v-6M2.5 20h19"/>',
    video: '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10.5l5-3v9l-5-3z"/>',
    code: '<path d="M8.5 8L4.5 12l4 4M15.5 8l4 4-4 4M13.5 5.5l-3 13"/>',
    target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
    sms: '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    pen: '<path d="M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10z"/><path d="M13.5 7.5l3 3"/>',
    play: '<path d="M7 4.5l12.5 7.5L7 19.5z"/>',
    fb: '<path d="M14.5 8H17V4.2h-2.8A4.2 4.2 0 0 0 10 8.4V11H7.5v3.8H10V21h3.8v-6.2h2.7l.5-3.8h-3.2V8.9c0-.6.3-.9.7-.9z"/>',
    star: '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
  };
  const EMOJI = {
    "🛒": "cart", "👤": "user", "🚚": "truck", "📦": "box", "🔍": "search", "⌕": "search", "☰": "menu", "🏠": "home", "🛍️": "bag", "🛍": "bag",
    "💬": "chat", "📞": "phone", "💵": "cash", "✅": "checkc", "↩️": "ret", "↩": "ret", "🎁": "gift", "🛡️": "shield", "🛡": "shield", "♡": "heart",
    "⚡": "bolt", "📍": "pin", "✉️": "mail", "✉": "mail", "⏰": "clock", "⏳": "clock", "🔥": "flame", "🎯": "target", "📂": "grid", "👀": "eye",
    "🔄": "refresh", "🔒": "lock", "💳": "card", "🎟️": "ticket", "🎟": "ticket", "🗑": "trash", "📖": "book", "🌿": "leaf", "🌾": "leaf", "🌸": "spark",
    "👗": "hanger", "💍": "gem", "📈": "chart", "📊": "chart", "🎬": "video", "🧩": "code", "📩": "sms", "✨": "spark", "🎉": "spark", "💖": "heart", "🎧": "bolt", "✏️": "pen", "▶": "play", "▶️": "play", "📘": "fb", "✏": "pen", "📱": "phone", "📚": "book",
  };
  const svg = (n, cls = "") => `<svg class="ssi ${cls}" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${P[n] || P.spark}</svg>`;
  const keys = Object.keys(EMOJI).sort((a, b) => b.length - a.length).map((k) => k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  const RE = new RegExp("(" + keys.join("|") + ")\\uFE0F?", "g");
  const RE1 = new RegExp("(" + keys.join("|") + ")");
  function iconize(root) {
    if (!root) return;
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: (n) => (n.parentNode && /^(SCRIPT|STYLE|TEXTAREA|OPTION)$/.test(n.parentNode.nodeName) ? NodeFilter.FILTER_REJECT : RE1.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP) });
    const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach((t) => {
      RE.lastIndex = 0;
      const html = t.nodeValue.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c])).replace(RE, (m, e) => svg(EMOJI[e]));
      const span = document.createElement("span"); span.innerHTML = html;
      t.replaceWith(...span.childNodes);
    });
  }
  const style = document.createElement("style");
  style.textContent = ".ssi{display:inline-block;width:1.05em;height:1.05em;vertical-align:-.16em;flex-shrink:0}";
  document.head.appendChild(style);
  window.SSI = { svg, iconize, has: (n) => !!P[n] };
  // touch swipe for sliders: swipe(el, next, prev). Horizontal swipes only, vertical scrolling stays free.
  SSI.swipe = function (el, next, prev) {
    if (!el || el.dataset.swipe) return; el.dataset.swipe = "1"; el.style.touchAction = "pan-y";
    let x0 = null, y0 = 0, last = 0;
    el.addEventListener("touchstart", (e) => { const t = e.touches[0]; x0 = t.clientX; y0 = t.clientY; }, { passive: true });
    el.addEventListener("touchend", (e) => {
      if (x0 === null) return; const t = e.changedTouches[0]; const dx = t.clientX - x0, dy = t.clientY - y0; x0 = null;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.2) { (dx < 0 ? next : prev)(); last = Date.now(); }
    }, { passive: true });
    // a swipe must not also open the slide's link
    el.addEventListener("click", (e) => { if (Date.now() - last < 450) { e.preventDefault(); e.stopPropagation(); } }, true);
  };

  // auto mode: swap emoji on load and in anything rendered later (carts, modals, toasts, page changes)
  function start() {
    iconize(document.body);
    new MutationObserver((ms) => ms.forEach((m) => m.addedNodes.forEach((n) => {
      if (n.nodeType === 1) iconize(n); else if (n.nodeType === 3 && n.parentNode) iconize(n.parentNode);
    }))).observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
