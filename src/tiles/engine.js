/* One WebGL renderer for every tile wall of the page. Each wall owns a plain 2D canvas and receives its picture (Voralum brand sheet V10, engine.js, cut to what a wall needs). */
import { BoxGeometry, CanvasTexture, ClampToEdgeWrapping, Color, DirectionalLight, DynamicDrawUsage, InstancedBufferAttribute, InstancedMesh, Mesh, MeshBasicMaterial, MeshPhysicalMaterial, MeshStandardMaterial, NeutralToneMapping, Object3D, PCFShadowMap, PMREMGenerator, PerspectiveCamera, PlaneGeometry, Quaternion, SRGBColorSpace, Scene, Vector2, Vector3, WebGLRenderer } from 'three';
const T = { BoxGeometry, CanvasTexture, ClampToEdgeWrapping, Color, DirectionalLight, DynamicDrawUsage, InstancedBufferAttribute, InstancedMesh, Mesh, MeshBasicMaterial, MeshPhysicalMaterial, MeshStandardMaterial, NeutralToneMapping, Object3D, PMREMGenerator, PerspectiveCamera, PlaneGeometry, Quaternion, SRGBColorSpace, Scene, Vector2, Vector3 };
const VOR = window.VOR = { T, still: matchMedia('(prefers-reduced-motion: reduce)').matches, quality: 1, max: 1700, dpr: 1.5, clamp: (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)) };
let gw = 0, gh = 0;
VOR.start = () => {
  let R; try { R = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power', failIfMajorPerformanceCaveat: true }); } catch { return false; }
  const gl = R.getContext(), who = gl.getExtension('WEBGL_debug_renderer_info');
  if (who && /swiftshader|llvmpipe|software|basic render/i.test(gl.getParameter(who.UNMASKED_RENDERER_WEBGL)) && !window.VOR_SOFT) { R.dispose(); return false; } // no graphics card: the photograph stays
  R.setPixelRatio(1); R.setClearColor(0, 0); R.autoClear = false; R.outputColorSpace = SRGBColorSpace; R.shadowMap.enabled = true; R.shadowMap.type = PCFShadowMap;
  R.domElement.addEventListener('webglcontextlost', () => { VOR.hold = true; document.querySelectorAll('.wall.live').forEach(w => w.classList.remove('live')); });
  VOR.R = R; return true;
};
VOR.draw = (v, t, dt) => {
  const R = VOR.R, r = v.el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
  const k = Math.min(devicePixelRatio || 1, VOR.dpr) * VOR.quality * Math.min(1, VOR.max / r.width), w = Math.max(2, Math.round(r.width * k)), h = Math.max(2, Math.round(r.height * k));
  if (v.el.width !== w || v.el.height !== h) { v.el.width = w; v.el.height = h; }
  if (v.w !== w || v.h !== h) { v.w = w; v.h = h; v.s.size(w, h); }
  v.s.frame(t, dt, v);
  if (w > gw || h > gh) { gw = Math.max(gw, w); gh = Math.max(gh, h); R.setSize(gw, gh, false); }
  R.setViewport(0, 0, w, h); R.setScissor(0, 0, w, h); R.setScissorTest(true); R.setClearColor(0, 1); R.clear();
  R.toneMapping = v.s.tone; R.toneMappingExposure = v.s.exposure || 1; R.render(v.s.scene, v.s.camera);
  v.c.drawImage(R.domElement, 0, gh - h, w, h, 0, 0, w, h); v.host.classList.add('live');
};
