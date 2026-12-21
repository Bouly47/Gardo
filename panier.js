// ======================================================================
//  PANIER NORDILY : ajouter Gardo et Sloop, puis payer chez Polar.
//  Les liens de paiement se règlent dans boutique.js (section polar).
//  Polar vend un produit par paiement : avec les deux logiciels dans le
//  panier, le client paie le produit « Ensemble Gardo + Sloop ».
// ======================================================================
(function () {
  var B = window.BOUTIQUE || {}, P = B.polar || {}, $ = function (i) { return document.getElementById(i); };
  var prix = function (v, l) { return window.prixBoutique ? prixBoutique(v, l) : v.toFixed(2) + ' $'; };
  var web = function (u) { return /^https:\/\//.test(u || '') ? u : ''; };
  var ITEMS = {
    gardo: { p: (B.gardo || {}).prix || 19.99, img: 'img/icon-512.png', d: { fr: 'Inventaire photo · téléphone, tablette et ordinateur', en: 'Photo inventory · phone, tablet and computer', es: 'Inventario con fotos · teléfono, tableta y computadora' } },
    sloop: { p: (B.sloop || {}).prix || 4.99, img: 'img/sloop/icone.png', d: { fr: 'Vos fichiers sur GitHub · Windows, Mac et Linux', en: 'Your files on GitHub · Windows, Mac and Linux', es: 'Sus archivos en GitHub · Windows, Mac y Linux' } }
  };
  var both = (B.ensemble || {}).prix || ITEMS.gardo.p + ITEMS.sloop.p;
  var W = {
    fr: { cart: 'Panier', title: 'Votre panier', empty: 'Votre panier est vide.', rm: 'Retirer', tot: 'Total', pay: 'Payer', close: 'Fermer', added: 'Ajouté au panier', once: 'Une seule fois, plus les taxes de votre région, calculées à l’étape suivante.', safe: 'Paiement sécurisé par Polar : carte de crédit, Apple Pay ou Google Pay. Ce site ne voit jamais votre carte.', duo: 'Les deux ensemble', soon: 'Le paiement en ligne ouvre bientôt. Vous pourrez alors payer ce panier en un clic.', more: 'Ajouter aussi', keep: 'Continuer à magasiner' },
    en: { cart: 'Cart', title: 'Your cart', empty: 'Your cart is empty.', rm: 'Remove', tot: 'Total', pay: 'Pay', close: 'Close', added: 'Added to cart', once: 'One time, plus your region’s taxes, worked out at the next step.', safe: 'Secure payment by Polar: credit card, Apple Pay or Google Pay. This site never sees your card.', duo: 'Both together', soon: 'Online payment opens soon. You will then be able to pay for this cart in one click.', more: 'Also add', keep: 'Keep shopping' },
    es: { cart: 'Carrito', title: 'Su carrito', empty: 'Su carrito está vacío.', rm: 'Quitar', tot: 'Total', pay: 'Pagar', close: 'Cerrar', added: 'Añadido al carrito', once: 'Un solo pago, más los impuestos de su región, calculados en el paso siguiente.', safe: 'Pago seguro con Polar: tarjeta de crédito, Apple Pay o Google Pay. Este sitio nunca ve su tarjeta.', duo: 'Los dos juntos', soon: 'El pago en línea abrirá pronto. Podrá pagar este carrito con un clic.', more: 'Añadir también', keep: 'Seguir comprando' }
  };
  var L = function () { var l = document.documentElement.lang; return W[l] ? l : 'fr'; };
  var load = function () { try { return JSON.parse(localStorage.getItem('nordily-panier') || '[]').filter(function (k) { return ITEMS[k]; }); } catch (e) { return []; } };
  var C = load();
  var save = function () { try { localStorage.setItem('nordily-panier', JSON.stringify(C)); } catch (e) {} };

  var css = document.createElement('style');
  css.textContent = '.pn-btn{position:relative;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 12px;border-radius:10px;border:1px solid #47638a;background:none;color:#fff;font:600 15px Inter,system-ui,sans-serif;cursor:pointer}.pn-btn:hover{background:#1a365c}.pn-btn svg{width:22px;height:22px}.pn-n{min-width:21px;height:21px;border-radius:11px;background:#ffcb3d;color:#0b1f3a;font-size:13px;font-weight:800;display:grid;place-items:center;padding:0 5px}.pn-n[hidden]{display:none!important}' +
    '#pn{position:fixed;inset:0;z-index:100;display:flex;justify-content:flex-end;background:rgba(5,14,30,.55)}#pn[hidden]{display:none}' +
    '#pn .pn-box{width:min(420px,100%);height:100%;overflow:auto;background:#fff;color:#0f1f33;display:flex;flex-direction:column;font:16px/1.5 Inter,system-ui,sans-serif;box-shadow:-20px 0 50px rgba(0,0,0,.3)}' +
    ':root[data-theme=dark] #pn .pn-box{background:#0f2238;color:#eef3f9}@media (prefers-color-scheme:dark){:root:not([data-theme=light]) #pn .pn-box{background:#0f2238;color:#eef3f9}}' +
    '#pn header{position:static;display:flex;align-items:center;justify-content:space-between;padding:18px 20px;background:#0b1f3a;color:#fff;border:0}#pn h2{margin:0;font-size:21px}#pn header button{min-height:44px;padding:0 14px;border-radius:10px;border:1px solid #47638a;background:none;color:#fff;font:600 15px inherit;font-family:inherit;cursor:pointer}' +
    '#pn ul{list-style:none;margin:0;padding:6px 20px}#pn li{display:grid;grid-template-columns:52px minmax(0,1fr) auto;gap:12px;align-items:center;padding:14px 0;border-bottom:1px solid #d9e1ec}#pn li img{width:52px;height:52px;border-radius:12px}#pn li b{display:block}#pn li small{display:block;font-size:13px;opacity:.75;line-height:1.35}#pn li span{font-weight:700;text-align:end}' +
    '#pn .pn-rm{display:block;margin:4px 0 0 auto;min-height:32px;padding:0 10px;border:1px solid #d9e1ec;border-radius:8px;background:none;color:inherit;font:600 13px inherit;font-family:inherit;cursor:pointer}' +
    '#pn .pn-add{margin:4px 20px 0;display:flex;gap:12px;align-items:center;padding:12px;border:1px dashed #8aa0bf;border-radius:12px;background:none;color:inherit;font:inherit;text-align:start;cursor:pointer;width:calc(100% - 40px)}#pn .pn-add img{width:36px;height:36px;border-radius:9px}' +
    '#pn .pn-sum{margin-top:auto;padding:18px 20px 22px;border-top:1px solid #d9e1ec;display:grid;gap:10px}#pn .pn-tot{display:flex;justify-content:space-between;align-items:end;font-weight:800;font-size:24px}#pn .pn-tot s{font-size:15px;font-weight:600;opacity:.6;margin-inline-end:8px}#pn p{margin:0;font-size:14px;opacity:.8}' +
    '#pn .pn-pay{min-height:52px;border-radius:12px;border:0;background:#1f5ad6;color:#fff;font:700 17px inherit;font-family:inherit;cursor:pointer}#pn .pn-pay:disabled{opacity:.5;cursor:not-allowed}#pn .pn-keep{min-height:44px;border:0;background:none;color:inherit;text-decoration:underline;font:600 15px inherit;font-family:inherit;cursor:pointer}#pn .pn-soon{background:#fff4d6;color:#5a3d00;border-radius:10px;padding:10px 12px;opacity:1}' +
    '#pn-toast{position:fixed;left:50%;bottom:24px;translate:-50% 0;z-index:101;background:#0b1f3a;color:#fff;border:1px solid #ffcb3d;border-radius:12px;padding:12px 18px;font:600 15px Inter,system-ui,sans-serif}@media(max-width:560px){.pn-btn .pn-w{display:none}}';
  document.head.appendChild(css);

  var bag = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 8h14l-1.200 12H6.200z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>';
  var btn = document.createElement('button');
  btn.type = 'button'; btn.className = 'pn-btn'; btn.innerHTML = bag + '<span class="pn-w"></span><span class="pn-n" hidden></span>';
  var lang = document.querySelector('header .lang');
  if (lang) lang.parentNode.insertBefore(btn, lang);
  var box = document.createElement('div');
  box.id = 'pn'; box.hidden = true; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-labelledby', 'pn-t');
  box.innerHTML = '<div class="pn-box"><header><h2 id="pn-t"></h2><button type="button" id="pn-x"></button></header><ul id="pn-l"></ul><div id="pn-a"></div><div class="pn-sum"><div class="pn-tot"><span id="pn-tl"></span><span><s id="pn-old"></s><span id="pn-tv"></span></span></div><p id="pn-once"></p><button type="button" class="pn-pay" id="pn-pay"></button><p class="pn-soon" id="pn-soon" role="status" hidden></p><p id="pn-safe"></p><button type="button" class="pn-keep" id="pn-keep"></button></div></div>';
  document.body.appendChild(box);

  var total = function () { return C.length === 2 ? both : C.reduce(function (s, k) { return s + ITEMS[k].p; }, 0); };
  var link = function () { return web(C.length === 2 ? P.ensemble : C.length ? P[C[0]] : ''); };
  function draw() {
    var l = L(), w = W[l];
    btn.querySelector('.pn-w').textContent = w.cart; btn.setAttribute('aria-label', w.cart + (C.length ? ' (' + C.length + ')' : ''));
    var n = btn.querySelector('.pn-n'); n.textContent = C.length; n.hidden = !C.length;
    $('pn-t').textContent = w.title; $('pn-x').textContent = w.close; $('pn-keep').textContent = w.keep;
    $('pn-l').innerHTML = C.length ? C.map(function (k) { var it = ITEMS[k]; return '<li><img src="' + it.img + '" alt=""><div><b>' + (k === 'gardo' ? 'Gardo' : 'Sloop') + '</b><small>' + it.d[l] + '</small></div><div><span>' + prix(it.p, l) + '</span><button type="button" class="pn-rm" data-rm="' + k + '">' + w.rm + '</button></div></li>'; }).join('') : '<li style="display:block;border:0">' + w.empty + '</li>';
    var other = C.length === 1 ? (C[0] === 'gardo' ? 'sloop' : 'gardo') : '';
    $('pn-a').innerHTML = other ? '<button type="button" class="pn-add" data-add="' + other + '"><img src="' + ITEMS[other].img + '" alt=""><span>' + w.more + ' <b>' + (other === 'gardo' ? 'Gardo' : 'Sloop') + '</b>, ' + prix(ITEMS[other].p, l) + '</span></button>' : '';
    var t = total(), sum = ITEMS.gardo.p + ITEMS.sloop.p;
    $('pn-tl').textContent = C.length === 2 && both < sum ? w.duo : w.tot;
    $('pn-old').textContent = C.length === 2 && both < sum ? prix(sum, l) : '';
    $('pn-tv').textContent = prix(t, l);
    $('pn-once').textContent = w.once; $('pn-safe').textContent = w.safe; $('pn-soon').textContent = w.soon;
    $('pn-pay').textContent = w.pay + (C.length ? ' ' + prix(t, l) : ''); $('pn-pay').disabled = !C.length;
  }
  var last = null;
  function open() { last = document.activeElement; $('pn-soon').hidden = true; draw(); box.hidden = false; $('pn-x').focus(); }
  function shut() { box.hidden = true; if (last && last.focus) last.focus(); }
  function add(k) { if (C.indexOf(k) < 0) C.push(k); save(); open(); }
  btn.addEventListener('click', open);
  $('pn-x').addEventListener('click', shut); $('pn-keep').addEventListener('click', shut);
  box.addEventListener('click', function (e) {
    if (e.target === box) return shut();
    var r = e.target.closest('[data-rm]'), a = e.target.closest('[data-add]');
    if (r) { C = C.filter(function (k) { return k !== r.dataset.rm; }); save(); draw(); }
    if (a) { add(a.dataset.add); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !box.hidden) shut(); });
  $('pn-pay').addEventListener('click', function () {
    var u = link();
    if (!u) { $('pn-soon').hidden = false; return; }
    C = []; save(); location.href = u;
  });
  // Every "Buy" button marked data-cart adds its product, before the page's own handlers run.
  window.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-cart]');
    if (!b || !ITEMS[b.dataset.cart] || (b.dataset.cart === 'sloop' && !((B.sloop || {}).prix > 0))) return;
    e.preventDefault(); e.stopImmediatePropagation(); add(b.dataset.cart);
  }, true);
  new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  window.addEventListener('storage', function () { C = load(); draw(); });
  draw();
})();
