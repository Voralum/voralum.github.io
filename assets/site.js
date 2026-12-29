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

/* the tray: three sample cases, one at a time. Approve, leave or take it back; the text can be changed first. Nothing is sent */
const tray = $('.tray');
if (tray) {
  const d = tray.dataset, cases = $$('.case', tray), picks = document.createElement('div'), make = (cls, text) => Object.assign(document.createElement('button'), { type: 'button', className: cls, textContent: text });
  picks.className = 'picks'; picks.setAttribute('role', 'group'); picks.setAttribute('aria-label', d.nav);
  const show = n => cases.forEach((c, i) => { c.classList.toggle('on', i === n); picks.children[i].setAttribute('aria-pressed', i === n); });
  cases.forEach((c, i) => {
    const pick = make('', ''), name = document.createElement('span'), tag = document.createElement('i'), acts = document.createElement('p'), said = document.createElement('span'), text = $('textarea', c);
    const yes = make('btn', d.yes), no = make('txt', d.no), undo = make('txt', d.undo);
    name.textContent = $('h3', c).textContent; acts.className = 'acts'; said.className = 'said'; said.setAttribute('role', 'status'); pick.append(name, tag); picks.append(pick);
    const set = state => { // '' waits, 'yes' or 'no' is decided
      name.className = state ? '' : 'dot'; tag.textContent = state === 'yes' ? d.tagyes : state ? d.tagno : '';
      said.textContent = state === 'yes' ? c.dataset.ok : state ? d.off : ''; c.classList.toggle('shut', !!state); text.readOnly = !!state;
      yes.hidden = no.hidden = !!state; undo.hidden = !state;
    };
    yes.addEventListener('click', () => { set('yes'); undo.focus({ preventScroll: true }); });
    no.addEventListener('click', () => { set('no'); undo.focus({ preventScroll: true }); });
    undo.addEventListener('click', () => { set(''); yes.focus({ preventScroll: true }); });
    pick.addEventListener('click', () => show(i));
    acts.append(yes, no, said, undo); c.append(acts); set('');
  });
  tray.prepend(picks); tray.classList.add('live'); show(0);
}

/* the hours: times by minutes by people, one square an hour, forty in a week */
const tool = $('.tool');
if (tool) {
  const num = new Intl.NumberFormat(lang, { maximumFractionDigits: 1 }), whole = new Intl.NumberFormat(lang, { maximumFractionDigits: 0 });
  const r = Object.fromEntries($$('[data-r]', tool).map(i => [i.dataset.r, i])), cells = $$('.week i', tool), pre = $$('[data-pre]', tool);
  const outputs = Object.entries(r).map(([k, input]) => [input, $(`[data-o="${k}"]`, tool)]);
  const hours = $('[data-h]', tool), year = $('[data-y]', tool);
  const showText = (node, text) => { if (node.textContent !== text) node.textContent = text; };
  const sum = () => {
    const h = r.v.value * r.m.value * r.p.value / 60, key = [r.v.value, r.m.value, r.p.value].join();
    outputs.forEach(([input, output]) => showText(output, input.value));
    showText(hours, `${h >= 100 ? whole.format(h) : num.format(h)} h`);
    showText(year, tool.dataset.year.replace('{h}', whole.format(h * 46)));
    const count = Math.round(h), active = h > 40 ? 'over' : 'on';
    cells.forEach((c, i) => {
      const state = i < count ? active : 'off';
      if (c.className !== state) c.className = state;
    });
    pre.forEach(b => {
      const pressed = String(b.dataset.pre === key);
      if (b.getAttribute('aria-pressed') !== pressed) b.setAttribute('aria-pressed', pressed);
    });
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
  const chips = $$('.chips button', desk);
  const bullet = c => '- ' + c.textContent;
  const sync = () => {
    const lines = letter.value.split('\n');
    chips.forEach(c => c.setAttribute('aria-pressed', lines.includes(bullet(c))));
    link();
  };
  chips.forEach(c => c.addEventListener('click', () => {
    const v = letter.value, lines = v.split('\n'), item = bullet(c), at = lines.indexOf(item);
    if (at >= 0) {
      lines.splice(at, 1);
      letter.value = lines.join('\n');
    } else {
      const list = [...v.matchAll(/^- .*(?:\n|$)/gm)].pop();
      const to = list ? list.index + list[0].length : v.endsWith(d.end) ? v.length - d.end.length : v.startsWith(d.start) ? d.start.length : v.length;
      const before = v.slice(0, to);
      const after = to === v.length && !v.endsWith('\n') ? '' : '\n';
      letter.value = before + (before && !before.endsWith('\n') ? '\n' : '') + item + after + v.slice(to);
    }
    sync();
  }));
  letter.addEventListener('input', sync);
  copy.addEventListener('click', async () => { try { await navigator.clipboard.writeText(d.mail); said.textContent = d.ok; } catch { said.textContent = d.bad; } });
  if (!letter.value) letter.value = d.start + d.end; // a reload may bring back what was written
  $('.js', desk).hidden = $('.pick', desk).hidden = $('.letter', desk).hidden = copy.hidden = false; sync();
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
