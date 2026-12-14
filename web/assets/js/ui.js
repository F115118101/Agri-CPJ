/* Agri-CPJ page chrome: definition cards, term marking, page box, formula-pane sync, cover photo loop.
   Loaded after the slide script; uses its globals ($, $$, T, lang, SLIDES, NUMBERED, FXA, markFx, KOPT, goSlide, reSpy).
   Glossary: assets/data/gloss.js (window.GL_DATA, built from gloss.json by tools/build.py); spellings: assets/data/alias.js. */
(() => {
'use strict';
const GL = window.GL_DATA || {};
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const L = (en, zh) => (document.documentElement.dataset.lang === 'en' ? en : zh);
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ======================= symbols inside formulas ======================= */
/* every symbol entry with a "tex" field, plus a few extra spellings used by the slide formulas */
const EXTRA = window.GL_ALIAS_TEX || {};
const FORMS = [];
for (const [k, v] of Object.entries(GL)) {
  if (v.kind === 'symbol' && v.tex && !/[=,]|\\in\b/.test(v.tex)) FORMS.push([v.tex, k]);
  (v.alt || []).forEach(t => FORMS.push([t, k]));
}
for (const [t, k] of Object.entries(EXTRA)) if (GL[k]) FORMS.push([t, k]);
FORMS.sort((a, b) => b[0].length - a[0].length);
const TEX2KEY = new Map(FORMS.map(([t, k]) => [t.replace(/\s+/g, ''), k]));
const isLetter = c => /[A-Za-z]/.test(c || '');
/* regions never tagged: \text{…}, \mathrm{…} (single letters only), the key argument of \htmlData / \htmlClass, \begin{…}/\end{…} */
function protectedRanges(src){
  const out = [], re = /\\(text|mathrm|operatorname|htmlData|htmlClass|begin|end)\{/g; let m;
  while ((m = re.exec(src))) { let i = re.lastIndex, d = 1; while (i < src.length && d) { if (src[i] === '{') d++; else if (src[i] === '}') d--; i++; }
    out.push([re.lastIndex, i - 1, m[1]]); }
  return out;
}
window.glTagTex = function (src){
  if (!FORMS.length || src.includes('\\htmlData{g=')) return src;
  const prot = protectedRanges(src), hits = [], taken = new Uint8Array(src.length);
  const inProt = (i, single) => prot.some(([a, b, kind]) => i >= a && i < b && (kind !== 'mathrm' || single));
  for (const [form, key] of FORMS) {
    const single = form.length === 1 || /^\\?[A-Za-z]+$/.test(form) && form.length <= 2;
    let i = src.indexOf(form);
    while (i >= 0) {
      const j = i + form.length, before = src[i - 1], after = src[j];
      let ok = !inProt(i, single) && !taken.subarray(i, j).some(Boolean);
      if (ok && isLetter(form[0])) ok = !isLetter(before) && before !== '\\';
      if (ok && isLetter(form[form.length - 1])) ok = !isLetter(after) && after !== '_' && after !== '^' && after !== "'";
      if (ok) { hits.push([i, j, key]); taken.fill(1, i, j); }
      i = src.indexOf(form, i + 1);
    }
  }
  if (!hits.length) return src;
  hits.sort((a, b) => b[0] - a[0]);
  let out = src;
  for (const [i, j, key] of hits) out = out.slice(0, i) + `{\\htmlData{g=${key}}{${out.slice(i, j)}}}` + out.slice(j);
  return out;
};
window.glKeyForTex = function (tex){
  const t = tex.replace(/\\htmlData\{[^{}]*\}\{((?:[^{}]|\{[^{}]*\})*)\}/g, '$1').replace(/\s+/g, '');
  return TEX2KEY.get(t) || null;
};

/* ======================= definition cards ======================= */
const KIND = {term: ['Term', '名詞'], model: ['Model', '模型'], dataset: ['Dataset', '資料集'], metric: ['Statistic', '統計與指標'],
  symbol: ['Symbol', '符號'], formula: ['Formula', '公式'], agri: ['Plant pathology', '植物病理']};
const stack = [];               // open cards, index = depth
function renderInline(el){ el.querySelectorAll('.pk-tex').forEach(t => { try { katex.render(t.dataset.tex, t, Object.assign({displayMode: t.classList.contains('d')}, KOPT)); } catch (e) { t.textContent = t.dataset.tex; } }); }
function cardHTML(key){
  const g = GL[key]; if (!g) return '';
  const en = document.documentElement.dataset.lang === 'en';
  const kind = KIND[g.kind] || KIND.term;
  const title = en ? (g.en || g.zh) : (g.zh || g.en), alt = en ? '' : (g.en && g.en !== g.zh ? g.en : '');
  const tex = g.tex && window.katex ? `<div class="pop-tex"><span class="pk-tex d" data-tex="${esc(g.tex)}"></span></div>` : '';
  const val = g.val ? `<p class="pop-now">${L('Value in the paper', '論文數值')}：<b>${esc(g.val)}</b></p>` : '';
  const src = en ? (g.srcEn || g.src) : g.src;
  const ext = /通用|standard|本頁|derived/i.test(src || '');
  const see = (g.see || []).filter(k => GL[k]).map(k => `<button type="button" class="term" data-g="${k}">${esc(en ? (GL[k].en || GL[k].zh) : (GL[k].zh || GL[k].en))}</button>`).join('');
  return `<button type="button" class="pop-x" aria-label="${L('Close', '關閉')}"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 2l10 10M12 2L2 12" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>`
    + `<p class="pop-kind">${L(kind[0], kind[1])}</p><p class="pop-t" id="pop-t-${stack.length}">${esc(title)}${alt ? `<small>${esc(alt)}</small>` : ''}</p>${tex}`
    + `<p class="pop-d">${en ? (g.de || g.dz) : (g.dz || g.de)}</p>${val}`
    + (src ? `<p class="pop-src${ext ? ' ext' : ''}">${L('Source', '出處')}：${esc(src)}</p>` : '')
    + (see ? `<div class="pop-see"><span>${L('See also', '相關')}</span>${see}</div>` : '');
}
function place(pop, anchor){
  const r = anchor.getBoundingClientRect(), vw = innerWidth, vh = innerHeight;
  if (vw <= 700) { pop.style.left = '8px'; pop.style.top = ''; return; }
  const w = pop.offsetWidth, h = pop.offsetHeight, ax = clamp(r.left + Math.min(r.width / 2, 40), 8, vw - 8);
  const x = Math.round(Math.min(Math.max(ax - 36, 8), vw - w - 8));
  let y = r.bottom + 10, side = 'below';
  if (y + h > vh - 8 && r.top - h - 10 > 8) { y = r.top - h - 10; side = 'above'; }
  y = Math.max(8, Math.min(y, vh - h - 8));
  pop.style.left = x + 'px'; pop.style.top = Math.round(y) + 'px'; pop.dataset.side = side; pop.style.setProperty('--ax', Math.round(ax - x) + 'px');
}
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
function closeFrom(depth){
  while (stack.length > depth) { const it = stack.pop(); it.pop.remove(); it.anchor.removeAttribute('aria-expanded'); it.anchor.classList.remove('is-open'); }
}
function openCard(key, anchor){
  if (!GL[key]) return;
  const inPop = anchor.closest('.pop'), depth = inPop ? +inPop.dataset.depth + 1 : 0;
  const same = stack[depth] && stack[depth].anchor === anchor;
  closeFrom(depth);
  if (same || depth > 6) return;
  const pop = document.createElement('div');
  pop.className = 'pop'; pop.dataset.depth = depth; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-labelledby', 'pop-t-' + depth);
  pop.innerHTML = cardHTML(key); document.body.append(pop);
  if (window.katex) renderInline(pop);
  wrapTerms(pop.querySelector('.pop-d'), key);
  anchor.setAttribute('aria-expanded', 'true'); anchor.classList.add('is-open');
  stack.push({pop, anchor, key}); place(pop, anchor);
  pop.querySelector('.pop-x').addEventListener('click', ev => { ev.stopPropagation(); closeFrom(depth); anchor.focus && anchor.focus({preventScroll: true}); });
}
document.addEventListener('click', e => {
  const trg = e.target.closest && e.target.closest('[data-g]');
  if (trg && !e.target.closest('.pop-x')) {
    if (getSelection && String(getSelection()).length > 1 && !trg.matches('button')) return;
    e.preventDefault(); e.stopPropagation();
    const st = trg.closest('.fx-step'); if (st && st.closest('.fg')) { const sec = st.closest('.fg').dataset.sec; FXA[sec] = +st.dataset.i; markFx(sec); }
    openCard(trg.dataset.g, trg); return;
  }
  const inPop = e.target.closest && e.target.closest('.pop');
  if (inPop) { closeFrom(+inPop.dataset.depth + 1); return; }
  if (stack.length) closeFrom(0);
}, true);
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && stack.length) { const it = stack[stack.length - 1]; closeFrom(stack.length - 1); it.anchor.focus && it.anchor.focus({preventScroll: true}); e.stopPropagation(); return; }
  const t = e.target;
  if ((e.key === 'Enter' || e.key === ' ') && t.matches && t.matches('[data-g]:not(button)')) { e.preventDefault(); openCard(t.dataset.g, t); }
}, true);
let placing = 0;
const placeAll = () => { if (placing) return; placing = requestAnimationFrame(() => { placing = 0;
  stack.forEach((it, d) => { const r = it.anchor.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight || !it.anchor.isConnected) { closeFrom(d); } else place(it.pop, it.anchor); }); }); };
addEventListener('scroll', placeAll, {passive: true, capture: true}); addEventListener('resize', placeAll);
document.addEventListener('agri:lang', () => closeFrom(0));

/* ======================= term marking in slide text ======================= */
/* key -> spellings to look for; only the first hit per slide and language is marked */
const ALIAS = window.GL_ALIAS || {};
const SKIP = '.cover,button,a,code,svg,.katex,.term,.badge,.seg,.kval,.score-v,.pop-t,.pop-kind,.pop-src,.pop-see,h1,h2,.sec-num,.eyebrow,.cov-top,.cov-auth,.cov-en,.end-refs,.end-credit,.ref,label,[data-noterm]';
let RX = null, RXKEY = null;
function buildRx(){
  const pairs = [];
  for (const [k, v] of Object.entries(ALIAS)) if (GL[k]) [...(v.zh || []), ...(v.en || [])].forEach(f => pairs.push([f, k]));
  pairs.sort((a, b) => b[0].length - a[0].length);
  RXKEY = new Map(pairs.map(([f, k]) => [f.toLowerCase(), k]));
  const parts = pairs.map(([f]) => { const e = f.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); return /^[\x00-\x7F]+$/.test(f) ? `(?<![A-Za-z0-9_\\-])${e}(?![A-Za-z0-9_])` : e; });
  RX = parts.length ? new RegExp(parts.join('|'), 'gi') : null;
}
function wrapTerms(root, selfKey){
  if (!root) return; if (!RX) buildRx(); if (!RX) return;
  const seen = new Set(selfKey ? [selfKey] : []);
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {acceptNode: n => {
    const p = n.parentElement; if (!p || p.closest(SKIP) || !n.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
    return NodeFilter.FILTER_ACCEPT; }});
  const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const n of nodes) {
    const langEl = n.parentElement.closest('[lang]'), lk = langEl ? langEl.getAttribute('lang').slice(0, 2) : 'x';
    RX.lastIndex = 0; let m, last = 0; const txt = n.nodeValue, frag = document.createDocumentFragment(); let any = false;
    while ((m = RX.exec(txt))) {
      const key = RXKEY.get(m[0].toLowerCase()); const tag = lk + ':' + key;
      if (!key || seen.has(tag) || seen.has(key) && selfKey) continue;
      seen.add(tag); any = true;
      frag.append(txt.slice(last, m.index));
      const b = document.createElement('button'); b.type = 'button'; b.className = 'term'; b.dataset.g = key; b.textContent = m[0]; frag.append(b);
      last = m.index + m[0].length;
    }
    if (any) { frag.append(txt.slice(last)); n.replaceWith(frag); }
  }
}
window.glWrapTerms = wrapTerms;
/* slide text is static except for a few widget outputs; mark each slide once */
function markSlides(){ $$('.slide .sin').forEach(sin => { if (!sin.dataset.termed) { sin.dataset.termed = '1'; wrapTerms(sin); } }); }

/* ======================= page box (bottom right) ======================= */
const pager = document.createElement('nav');
pager.className = 'pager'; pager.setAttribute('aria-label', 'Slides');
pager.innerHTML = `<button type="button" class="pg-step" id="pg-prev">‹</button><button type="button" class="pg-num" id="pg-num" aria-expanded="false" aria-controls="pg-list"><span class="pg-n"><b id="pg-cur">—</b><span id="pg-tot"></span></span><span class="pg-sec" id="pg-sec"></span></button><button type="button" class="pg-step" id="pg-next">›</button>`;
const list = document.createElement('div'); list.className = 'pg-list'; list.id = 'pg-list'; list.hidden = true;
document.body.append(pager, list);
const secName = s => { const sec = s.dataset.sec;
  if (sec === 'cover') return L('Cover', '封面'); if (sec === 'end') return L('Back cover', '封底'); if (sec === 'top') return L('Overview', '總覽');
  const t = (typeof SEC_T !== 'undefined' && SEC_T[sec]); return t ? `${t[0]} ${L(t[1], t[2])}` : ''; };
const slideTitle = s => { const h = s.querySelector('h2 [lang="' + (document.documentElement.dataset.lang === 'en' ? 'en' : 'zh') + '"]') || s.querySelector('h2, h1'); return h ? h.textContent.trim() : secName(s); };
function drawPager(i){
  const s = SLIDES[i]; if (!s) return;
  const no = s.dataset.no, cur = $('#pg-cur');
  cur.textContent = no ? String(no).padStart(2, '0') : (s.dataset.sec === 'cover' ? L('Cover', '封面') : L('End', '封底'));
  cur.classList.toggle('word', !no);
  $('#pg-tot').textContent = no ? `/ ${NUMBERED.length}` : '';
  $('#pg-sec').textContent = secName(s);
  $('#pg-prev').disabled = i <= 0; $('#pg-next').disabled = i >= SLIDES.length - 1;
  $('#pg-prev').setAttribute('aria-label', L('Previous slide', '上一頁')); $('#pg-next').setAttribute('aria-label', L('Next slide', '下一頁'));
  $('#pg-num').setAttribute('aria-label', L(`Slide ${no || ''}, list of slides`, `第 ${no || ''} 頁，開啟投影片清單`));
  list.querySelectorAll('a').forEach(a => a.setAttribute('aria-current', String(+a.dataset.i === i)));
}
function drawList(){
  let html = '', last = null;
  SLIDES.forEach((s, i) => { const sec = s.dataset.sec;
    if (sec !== last) { html += `<p class="grp-h">${esc(secName(s))}</p>`; last = sec; }
    html += `<a href="#${s.id || ''}" data-i="${i}"><span>${s.dataset.no ? String(s.dataset.no).padStart(2, '0') : '·'}</span><span>${esc(slideTitle(s))}</span></a>`; });
  list.innerHTML = html;
}
const toggleList = open => { const o = open ?? list.hidden; list.hidden = !o; $('#pg-num').setAttribute('aria-expanded', String(o)); if (o) { drawList(); drawPager(curIdx); const a = list.querySelector('[aria-current="true"]'); a && a.scrollIntoView({block: 'nearest'}); a && a.focus(); } };
let curIdx = 0;
$('#pg-prev').addEventListener('click', () => goSlide(curIdx - 1));
$('#pg-next').addEventListener('click', () => goSlide(curIdx + 1));
$('#pg-num').addEventListener('click', e => { e.stopPropagation(); toggleList(); });
list.addEventListener('click', e => { const a = e.target.closest('a'); if (!a) return; e.preventDefault(); toggleList(false); goSlide(+a.dataset.i); });
document.addEventListener('click', e => { if (!list.hidden && !e.target.closest('.pg-list, .pager')) toggleList(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !list.hidden) { toggleList(false); $('#pg-num').focus(); } });
document.addEventListener('agri:slide', e => { curIdx = e.detail; drawPager(curIdx); });

/* ======================= formula pane sync ======================= */
const MODES = ['off', 'sec', 'slide'], MODE_T = {off: ['free', '不同步'], sec: ['by unit', '跟單元'], slide: ['by slide', '跟投影片']};
const syncBtn = $('#sync-btn');
function setSync(m, save){
  if (!MODES.includes(m)) m = 'sec';
  document.documentElement.dataset.sync = m;
  if (syncBtn) { syncBtn.dataset.mode = m; $('#sync-zh').textContent = MODE_T[m][1]; $('#sync-en').textContent = MODE_T[m][0];
    syncBtn.title = L('Formula column: free / by unit / by slide (key S)', '公式欄：不同步／跟單元／跟投影片（按 S 切換）'); }
  if (save) { try { localStorage.setItem('agricpj-sync', m); } catch (e) {} }
  if (m !== 'off' && window.reSpy) reSpy();
}
syncBtn && syncBtn.addEventListener('click', () => setSync(MODES[(MODES.indexOf(document.documentElement.dataset.sync) + 1) % 3], true));
document.addEventListener('keydown', e => {
  if (e.altKey || e.ctrlKey || e.metaKey || /^(input|textarea|select)$/i.test(e.target.tagName)) return;
  if (e.key === 's' || e.key === 'S') setSync(MODES[(MODES.indexOf(document.documentElement.dataset.sync) + 1) % 3], true);
});

/* ======================= cover photo loop ======================= */
const ph = $('#cov-ph'), cap = $('#cov-cap'), dots = $('#cov-dots');
if (ph) {
  const imgs = [...ph.querySelectorAll('img')]; let k = 0, timer = 0, visible = true;
  dots.innerHTML = imgs.map(() => '<i></i>').join('');
  const show = j => { k = (j + imgs.length) % imgs.length;
    imgs.forEach((im, i) => { if (i === k) { im.classList.remove('on'); void im.offsetWidth; im.classList.add('on'); } else im.classList.remove('on'); });
    [...dots.children].forEach((d, i) => d.classList.toggle('on', i === k));
    cap.innerHTML = L('Photo: ', '照片：') + (document.documentElement.dataset.lang === 'en' ? imgs[k].dataset.en : imgs[k].dataset.zh); };
  const tick = () => { clearTimeout(timer); if (visible && !reduced() && !document.hidden) timer = setTimeout(() => { show(k + 1); tick(); }, 6500); };
  new IntersectionObserver(es => { visible = es[0].isIntersecting; tick(); }, {threshold: .25}).observe(ph);
  document.addEventListener('visibilitychange', tick);
  document.addEventListener('agri:lang', () => show(k));
  show(0); tick();
}

/* ======================= boot ======================= */
let sm = 'sec'; try { sm = new URLSearchParams(location.search).get('sync') || localStorage.getItem('agricpj-sync') || 'sec'; } catch (e) {}
setSync(sm, false);
markSlides();
document.addEventListener('agri:lang', () => { drawPager(curIdx); if (!list.hidden) drawList(); setSync(document.documentElement.dataset.sync, false); });
curIdx = Math.max(0, typeof curSlide === 'number' ? curSlide : 0); drawPager(curIdx);
})();
