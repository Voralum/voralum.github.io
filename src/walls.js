/* The tile walls. Loaded after the page, only on a computer that can draw them; until then, and without JavaScript, each wall is its photograph. */
import './tiles/engine.js';
import './tiles/slab.js';
import './tiles/kit.js';
import './tiles/oficio.js';
import './tiles/naranjo.js';
import './tiles/tandas.js';
import './tiles/mural.js';
const { VOR, TESELA: K, TANDAS, MURO } = window;
export const start = () => {
  if (!VOR.start()) return null;
  return [...document.querySelectorAll('.wall[data-mosaic]')].map(host => {
    const table = TANDAS.find(t => t.id === host.dataset.mosaic), canvas = document.createElement('canvas'); canvas.setAttribute('aria-hidden', 'true'); host.append(canvas);
    const v = K.view(canvas, MURO(table));
    canvas.addEventListener('click', e => { if (!v.s) return; v.at(e); v.turn(v.at2()); if (e.pointerType === 'touch') { v.p.x = v.p.y = .5; v.p.on = false; } });
    return { host, view: v, next: () => v.s && v.next(), moving: () => v.s && v.moving(), face: () => v.face() };
  });
};
export { VOR, K };
