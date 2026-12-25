// a slab with rounded edges (Voralum brand sheet V10, ceramic.js)
const { clamp } = window.VOR;
const slab = (T, d = .13, r = .035, w = 1) => { const k = 3, n = 2 * k + 1, g = new T.BoxGeometry(1, 1, 1, n, n, n), p = g.attributes.position, N = g.attributes.normal, D = [w, w, d], a = [0, 0, 0], v = new T.Vector3();
  for (let i = 0; i < p.count; i++) { const q = [p.getX(i), p.getY(i), p.getZ(i)], c = []; for (let e = 0; e < 3; e++) { const h = D[e] / 2, R = Math.min(r, h * .98), j = Math.round((q[e] + .5) * n), t = j <= k ? -h + R * j / k : h - R * (n - j) / k; c[e] = clamp(t, -h + R, h - R); a[e] = t - c[e]; } v.set(...a).normalize(); const R = Math.min(r, d / 2 * .98); p.setXYZ(i, c[0] + v.x * R, c[1] + v.y * R, c[2] + v.z * R); N.setXYZ(i, v.x, v.y, v.z); } return g; };
window.VOR.clay = { slab };
