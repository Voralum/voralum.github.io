/* Voralum. The page is complete without this file: it adds the living tile walls, the sum of hours and the email that writes itself. Nothing is stored or sent. */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const lang = document.documentElement.lang;

/* the menu shuts when it is used */
const menu = $('.menu');
if (menu) {
  menu.addEventListener('click', e => { if (e.target.closest('a')) menu.open = false; });
  addEventListener('keydown', e => { if (e.key === 'Escape' && menu.open) { menu.open = false; $('summary', menu).focus(); } });
  addEventListener('pointerdown', e => { if (menu.open && !menu.contains(e.target)) menu.open = false; });
}

/* the hours: times by minutes by people, one square an hour, forty in a week */
const tool = $('.tool');
if (tool) {
  const num = new Intl.NumberFormat(lang, { maximumFractionDigits: 1 }), whole = new Intl.NumberFormat(lang, { maximumFractionDigits: 0 });
  const r = Object.fromEntries($$('[data-r]', tool).map(i => [i.dataset.r, i])), cells = $$('.week i', tool), pre = $$('[data-pre]', tool);
  const sum = () => {
    const h = r.v.value * r.m.value * r.p.value / 60, key = [r.v.value, r.m.value, r.p.value].join();
    for (const k in r) $(`[data-o="${k}"]`, tool).textContent = r[k].value;
    $('[data-h]', tool).textContent = `${h >= 100 ? whole.format(h) : num.format(h)} h`;
    $('[data-y]', tool).textContent = tool.dataset.year.replace('{h}', whole.format(h * 46));
    cells.forEach((c, i) => { c.className = i < Math.round(h) ? h > 40 ? 'over' : 'on' : 'off'; });
    pre.forEach(b => b.setAttribute('aria-pressed', b.dataset.pre === key));
  };
  tool.addEventListener('input', sum);
  pre.forEach(b => b.addEventListener('click', () => { [r.v.value, r.m.value, r.p.value] = b.dataset.pre.split(','); sum(); }));
  $('.set', tool).hidden = false; sum();
}

/* the email: what is picked is written into the letter, the letter can be changed by hand, and it opens in their own mail program */
const desk = $('.desk');
if (desk) {
  const d = desk.dataset, said = $('[data-said]', desk), letter = $('textarea', desk), copy = $('[data-copy]', desk), open = $('[data-write]', desk);
  const link = () => { open.href = `mailto:${d.mail}?subject=${encodeURIComponent(d.subject)}&body=${encodeURIComponent(letter.value.replace(/\r?\n/g, '\r\n'))}`; };
  let last = d.start.length;
  $$('.chips button', desk).forEach(c => c.addEventListener('click', () => {
    const on = c.getAttribute('aria-pressed') !== 'true', line = `- ${c.textContent}\n`, v = letter.value, at = v.indexOf(line);
    c.setAttribute('aria-pressed', on);
    if (on && at < 0) { const list = [...v.matchAll(/^- .*\n/gm)].pop(), to = list ? list.index + list[0].length : Math.min(last, v.length); letter.value = v.slice(0, to) + line + v.slice(to); }
    if (!on && at >= 0) letter.value = v.slice(0, at) + v.slice(at + line.length);
    link();
  }));
  letter.addEventListener('input', link);
  copy.addEventListener('click', async () => { try { await navigator.clipboard.writeText(d.mail); said.textContent = d.ok; } catch { said.textContent = d.bad; } });
  if (!letter.value) letter.value = d.start + d.end; // a reload may bring back what was written
  $('.js', desk).hidden = $('.pick', desk).hidden = $('.letter', desk).hidden = copy.hidden = false; link();
}

/* the walls: fetched when one is about to be seen, never with reduced motion or saved data. Until they are ready, and where there is no graphics card, the picture stays */
const walls = $$('.wall[data-mosaic]'), calm = matchMedia('(prefers-reduced-motion: reduce)');
if (walls.length && !calm.matches && !navigator.connection?.saveData) {
  const near = new IntersectionObserver(async list => {
    if (!list.some(x => x.isIntersecting)) return;
    near.disconnect();
    let all; try { all = (await import(new URL(document.body.dataset.walls, document.baseURI))).start(); } catch { return; }
    if (!all) return;
    const sea = all.find(w => w.host.classList.contains('sea')), flip = sea && $('.flip', sea.host);
    if (!flip) return;
    const name = () => { flip.textContent = sea.face() % 2 ? flip.dataset.day : flip.dataset.night; };
    flip.addEventListener('click', () => { if (!sea.moving()) { sea.next(); name(); } });
    const shown = new MutationObserver(() => { flip.hidden = !sea.host.classList.contains('live'); });
    shown.observe(sea.host, { attributes: true, attributeFilter: ['class'] });
  }, { rootMargin: '300px' });
  const go = () => (window.requestIdleCallback || setTimeout)(() => walls.forEach(w => near.observe(w)));
  if (document.readyState === 'complete') go(); else addEventListener('load', go, { once: true });
}
})();
