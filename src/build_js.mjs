// Bundles the tile walls into one file: node src/build_js.mjs <folder of esbuild> <folder of three.module.js>
import { createRequire } from 'node:module'; import { pathToFileURL } from 'node:url'; import path from 'node:path';
const [es, three] = process.argv.slice(2), esbuild = createRequire(import.meta.url)(path.resolve(es)), here = path.dirname(new URL(import.meta.url).pathname.replace(/^\/(\w:)/, '$1'));
const r = await esbuild.build({ entryPoints: [path.join(decodeURIComponent(here), 'walls.js')], outfile: path.join(decodeURIComponent(here), '../assets/walls.js'), bundle: true, minify: true, format: 'esm', target: 'es2022', legalComments: 'eof', alias: { three: path.resolve(three, 'three.module.js') }, metafile: true });
console.log(Object.entries(r.metafile.outputs).map(([k, v]) => k + ' ' + v.bytes).join('\n'));
