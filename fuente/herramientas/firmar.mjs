// node herramientas/firmar.mjs llaves            → crea el par en llaves/ (la privada NUNCA se publica)
// node herramientas/firmar.mjs datos SALIDA [novedades.json]  → firma datos/datos.json
// La privada se lee de ACATUR_LLAVE_PRIVADA (JSON) o de llaves/privada.json.
import { webcrypto as c, createHash } from 'node:crypto'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), [q, salida, nov] = process.argv.slice(2), P = { name: 'ECDSA', namedCurve: 'P-256' };
if (q === 'llaves') {
  const d = path.join(R, 'llaves'); if (fs.existsSync(d + '/privada.json')) { console.error('Ya hay llaves en ' + d); process.exit(1); }
  const k = await c.subtle.generateKey(P, true, ['sign', 'verify']); fs.mkdirSync(d, { recursive: true });
  fs.writeFileSync(d + '/privada.json', JSON.stringify(await c.subtle.exportKey('jwk', k.privateKey)), { mode: 0o600 }); const { kty, crv, x, y } = await c.subtle.exportKey('jwk', k.publicKey); fs.writeFileSync(d + '/publica.json', JSON.stringify({ kty, crv, x, y })); console.log('Llaves creadas en', d);
} else if (q === 'datos' && salida) {
  const txt = fs.readFileSync(R + '/datos/datos.json', 'utf8'), d = JSON.parse(txt), k = await c.subtle.importKey('jwk', JSON.parse(process.env.ACATUR_LLAVE_PRIVADA || fs.readFileSync(R + '/llaves/privada.json', 'utf8')), P, false, ['sign']);
  const archivo = `datos-${d.serie}.json`, cuerpo = JSON.stringify({ serie: d.serie, fecha: d.fecha, archivo, bytes: Buffer.byteLength(txt), sha256: createHash('sha256').update(txt).digest('hex'), novedades: JSON.parse(fs.readFileSync(nov || R + '/datos/novedades.json', 'utf8')) });
  const firma = Buffer.from(await c.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, k, Buffer.from(cuerpo))).toString('base64');
  fs.mkdirSync(salida, { recursive: true }); for (const f of fs.readdirSync(salida)) if (/^datos-\d+\.json$/.test(f)) fs.unlinkSync(path.join(salida, f));
  fs.writeFileSync(path.join(salida, archivo), txt); fs.writeFileSync(path.join(salida, 'manifiesto.json'), JSON.stringify({ cuerpo, firma })); console.log('Firmado', archivo);
} else { console.error('Uso: llaves | datos SALIDA [novedades.json]'); process.exit(1); }
