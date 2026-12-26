// The private door of voralum.com. This file is public and says nothing private: what there is to read, and who may read
// it, lives in Firestore and its rules. Hiding things here protects nothing; the rules do.
import { initializeApp } from './firebase/firebase-app.js';
import { initializeAuth, indexedDBLocalPersistence, browserPopupRedirectResolver, GoogleAuthProvider, signInWithPopup, onAuthStateChanged, signOut } from './firebase/firebase-auth.js';
import { getFirestore, collection, doc, getDoc, getDocs, setDoc, serverTimestamp } from './firebase/firebase-firestore-lite.js';

const $ = (id) => document.getElementById(id);
const NAMES = { si: 'Sí', no: 'No', cambiar: 'Cambiar' };
const MAX_STORE = 200000;
let auth, db, docs = new Map(), answers = new Map(), now = null, opening = 0;

function view(name) { for (const v of ['door', 'home', 'reader']) $(v).hidden = v !== name; }
const denied = (e) => e && (e.code === 'permission-denied' || e.code === 'unauthenticated');

function door(text, ready = true) { view('door'); $('enter').disabled = !ready; $('door-note').textContent = text || ''; }

async function enter() {
  $('enter').disabled = true; $('door-note').textContent = 'Esperando a Google…';
  setTimeout(() => { $('enter').disabled = false; }, 4000);   // Safari is slow to say that the window was closed
  const provider = new GoogleAuthProvider(); provider.setCustomParameters({ prompt: 'select_account' });
  try { await signInWithPopup(auth, provider); } catch (e) {
    const quiet = ['auth/popup-closed-by-user', 'auth/cancelled-popup-request'].includes(e.code);
    door(quiet ? '' : e.code === 'auth/popup-blocked' ? 'El navegador ha cerrado la ventana de Google. Permite las ventanas emergentes y vuelve a tocar.'
      : e.code === 'auth/network-request-failed' ? 'No hay conexión con Google. Vuelve a probar.' : 'Google no ha dejado entrar (' + (e.code || 'error') + '). Vuelve a probar.');
  }
}

async function load() {
  view('home'); $('home-note').textContent = docs.size ? '' : 'Cargando…';
  try {
    const [d, a] = await Promise.all([getDocs(collection(db, 'privado')), getDocs(collection(db, 'privado_respuestas'))]);
    docs = new Map(d.docs.map((x) => [x.id, x.data()])); answers = new Map(a.docs.map((x) => [x.id, x.data()]));
  } catch (e) {
    if (denied(e)) { await signOut(auth); door('Esa cuenta no puede entrar aquí.'); return false; }
    $('home-note').textContent = 'No se ha podido cargar. Comprueba la conexión y recarga la página.'; return false;
  }
  list(); return true;
}

function state(id) {
  const a = answers.get(id);
  if (!a) return ['Nuevo', true];
  if (a.v !== docs.get(id).v) return ['Versión nueva', true];
  return [a.r ? NAMES[a.r] + (a.nota ? ', con nota' : '') : 'Con nota', false];
}

function list() {
  const rows = [...docs].sort((a, b) => b[1].at.toMillis() - a[1].at.toMillis()), topics = new Map();
  for (const r of rows) { const t = r[1].tema; if (!topics.has(t)) topics.set(t, []); topics.get(t).push(r); }
  $('home-note').textContent = rows.length ? '' : 'Todavía no hay nada para revisar. Lo que se suba aparecerá aquí.';
  $('topics').replaceChildren(...[...topics].map(([name, items]) => {
    const box = document.createElement('section'), h = document.createElement('h2'), ul = document.createElement('ul');
    h.textContent = name;
    for (const [id, d] of items) {
      const li = document.createElement('li'), b = document.createElement('button'), s = document.createElement('span'), t = document.createElement('time'), k = document.createElement('b');
      const when = d.at.toDate(), [text, fresh] = state(id);
      b.type = 'button'; s.textContent = d.titulo; t.dateTime = when.toISOString();
      t.textContent = when.toLocaleString('es-ES', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' });
      k.textContent = text; k.className = fresh ? 'new' : '';
      b.append(s, t, k); b.addEventListener('click', () => { location.hash = id; }); li.append(b); ul.append(li);
    }
    box.append(h, ul); return box;
  }));
}

async function bytes(id, d) {
  let done = 0; const parts = new Array(d.partes);
  const one = async (i) => {
    const s = await getDoc(doc(db, 'privado', id, 'c', d.v + '-' + i));
    if (!s.exists()) throw new Error('missing part');
    parts[i] = s.data().d.toUint8Array(); done++;
    if (d.partes > 2) $('read-note').textContent = 'Cargando, ' + Math.round(done / d.partes * 100) + ' %';
  };
  const queue = [...parts.keys()];
  await Promise.all([0, 1, 2, 3].map(async () => { while (queue.length) await one(queue.shift()); }));
  return new Response(new Blob(parts).stream().pipeThrough(new DecompressionStream('gzip'))).text();
}

// Each document keeps its own marks (the yes and no inside a page). They come out as text and are saved beside it.
async function saveMarks(n) {
  if (!n || n.marks === n.sent) return;
  const text = n.marks; n.sent = text;
  try { await setDoc(doc(db, 'privado_marcas', n.id), { s: text, v: n.v, at: serverTimestamp() }); if (now === n) said('Guardado'); }
  catch { n.sent = null; if (now === n) said('Lo que has marcado dentro no se ha guardado. Comprueba la conexión.', true); }
}
function closeDoc() { if (now) { clearTimeout(now.timer); saveMarks(now); } now = null; opening++; $('frame').replaceChildren(); }

async function open(id) {
  closeDoc(); const turn = opening, d = docs.get(id), a = answers.get(id);
  view('reader'); $('title').textContent = d.titulo; said(''); sheet(false);
  $('note').value = a ? a.nota : ''; paint(a && a.v === d.v ? a.r : ''); $('read-note').textContent = 'Cargando…';
  try {
    const [html, m] = await Promise.all([bytes(id, d), getDoc(doc(db, 'privado_marcas', id))]);
    if (turn !== opening) return;
    const frame = document.createElement('iframe'), store = m.exists() ? m.data().s : '{}';
    frame.setAttribute('sandbox', 'allow-scripts'); frame.setAttribute('allow', 'clipboard-write; fullscreen'); frame.title = d.titulo;
    now = { id, v: d.v, frame, html, marks: store, sent: store, timer: 0 };
    frame.src = 'visor.html'; $('frame').replaceChildren(frame);
  } catch (e) {
    if (turn !== opening) return;
    if (denied(e)) { await signOut(auth); door('La sesión ha caducado. Entra otra vez.'); return; }
    $('read-note').textContent = 'No se ha podido abrir. Vuelve y prueba otra vez.';
  }
}

addEventListener('message', (e) => {
  const n = now, m = e.data;
  if (!n || e.source !== n.frame.contentWindow || e.origin !== 'null' || !m || typeof m !== 'object') return;
  if (m.ready === true && n.html !== null) { n.frame.contentWindow.postMessage({ html: n.html, store: n.marks }, '*'); n.html = null; }   // '*': an isolated frame has no address of its own
  else if (m.drawn === true) $('read-note').textContent = '';
  else if (typeof m.store === 'string' && m.store.length < MAX_STORE) { n.marks = m.store; clearTimeout(n.timer); n.timer = setTimeout(() => saveMarks(n), 1200); }
  else if (typeof m.open === 'string') {
    let name = m.open.split(/[?#]/)[0].split('/').pop(); try { name = decodeURIComponent(name); } catch { /* as it came */ }
    const hit = [...docs].find(([, d]) => d.fichero === name);
    if (hit) location.hash = hit[0]; else said('Ese enlace no está subido aquí.', true);
  }
});

function said(text, bad = false) { $('saved').textContent = text; $('saved').className = bad ? 'bad' : ''; }
function paint(r) { for (const b of $('verdict').children) b.setAttribute('aria-pressed', String(b.dataset.v === r)); }
function sheet(on) { $('sheet').hidden = !on; $('open-note').setAttribute('aria-expanded', String(on)); if (on) $('note').focus(); }

async function answer(r, nota) {
  const n = now ? now.id : location.hash.slice(1), d = docs.get(n); if (!d) return false;
  const before = answers.get(n), old = before && before.v === d.v ? before.r : '';
  paint(r); said('Guardando…');
  try {
    await setDoc(doc(db, 'privado_respuestas', n), { r, nota, v: d.v, at: serverTimestamp() });
    answers.set(n, { r, nota, v: d.v }); said('Guardado'); return true;
  } catch (e) { paint(old); said(denied(e) ? 'No se ha guardado: la sesión ha caducado. Vuelve a entrar.' : 'No se ha guardado. Comprueba la conexión y repite.', true); return false; }
}
const chosen = () => { const b = $('verdict').querySelector('[aria-pressed="true"]'); return b ? b.dataset.v : ''; };

async function route() {
  if (!auth.currentUser) return;
  const id = location.hash.slice(1);
  if (id && !docs.has(id)) { if (!await load()) return; }
  if (id && docs.has(id)) { if (!now || now.id !== id) await open(id); return; }
  closeDoc(); if (docs.size) { view('home'); list(); } await load();
}

function start() {
  if (window.top !== window.self) { door('Abre esta página directamente, no dentro de otra.', false); return; }
  if (!('DecompressionStream' in window)) { door('Este navegador es demasiado antiguo para abrir los documentos.', false); return; }
  const app = initializeApp({ apiKey: 'AIzaSyDBPdEQMYilGoJJjPid66__R8G7SChq8CE', authDomain: 'library-of-knowledge-jsg.firebaseapp.com', projectId: 'library-of-knowledge-jsg', appId: '1:505228268115:web:fc66435796798acf1beca6' });
  auth = initializeAuth(app, { persistence: indexedDBLocalPersistence, popupRedirectResolver: browserPopupRedirectResolver });
  db = getFirestore(app);
  $('enter').addEventListener('click', enter);
  $('leave').addEventListener('click', async () => { docs.clear(); answers.clear(); $('topics').replaceChildren(); await signOut(auth); });
  $('back').addEventListener('click', () => { history.replaceState(null, '', location.pathname); route(); });
  $('verdict').addEventListener('click', async (e) => {
    const b = e.target.closest('button'); if (!b) return;
    const r = b.dataset.v === chosen() ? '' : b.dataset.v;
    if (r === 'cambiar') sheet(true);
    await answer(r, $('note').value.trim());
  });
  $('open-note').addEventListener('click', () => sheet($('sheet').hidden));
  $('shut').addEventListener('click', () => sheet(false));
  $('keep').addEventListener('click', async () => { if (await answer(chosen(), $('note').value.trim())) sheet(false); });
  addEventListener('hashchange', route);
  addEventListener('pagehide', () => saveMarks(now));
  document.addEventListener('visibilitychange', () => { if (document.hidden) saveMarks(now); });
  onAuthStateChanged(auth, (user) => { if (user) route(); else { closeDoc(); docs.clear(); answers.clear(); if ($('door').hidden || $('enter').disabled) door(''); } });
}
start();
