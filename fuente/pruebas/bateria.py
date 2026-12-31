"""Batería de navegador. Uso: python3 bateria.py   (Chrome; servicios externos simulados)"""
import datetime, re, sys
from comun import *
ok = mal = 0
def v(c, n):
    global ok, mal
    if c: ok += 1
    else: mal += 1; print('  FALLA', n)
DESBORDE = '''()=>{const W=document.documentElement.clientWidth,R=[];if(document.documentElement.scrollWidth>W+1)R.push('pagina '+document.documentElement.scrollWidth);
const d=document.querySelector('dialog[open]');for(const e of (d||document.body).querySelectorAll('h1,h2,h3,p,b,span,button,a,label,time,input,select,li')){if(e.closest('.chips,#puntos,#regla,.maplibregl-map,[hidden]')||!e.offsetParent)continue;const r=e.getBoundingClientRect();if(!r.width)continue;
if(r.right>W+1||r.left<-1)R.push('sale: '+e.textContent.slice(0,40));if(e.scrollWidth>e.clientWidth+1&&e.clientWidth&&getComputedStyle(e).display!=='inline'&&!/INPUT|SELECT/.test(e.tagName))R.push('cortado: '+e.tagName+' '+e.textContent.slice(0,40));
if(/BUTTON|SELECT/.test(e.tagName)&&r.height<30)R.push('chico: '+e.textContent.slice(0,30))}return R.slice(0,5)}'''
RESTO = '()=>document.body.innerText.match(/undefined|NaN|\\[object|\\{[a-z]\\}|\\bnull\\b/)?.[0]||""'
def pagina(b, url, idi='es', w=390, h=800, tema='claro', ubi=(16.8486, -99.9025), sw='block', **k):
    c = b.new_context(viewport=dict(width=w, height=h), locale='es-MX', has_touch=w < 900, is_mobile=w < 900, service_workers=sw, **(dict(geolocation=dict(latitude=ubi[0], longitude=ubi[1]), permissions=['geolocation']) if ubi else {})); simular(c, **k)
    g = c.new_page(); g.errores = []; g.on('pageerror', lambda e: g.errores.append(str(e))); g.on('console', lambda m: g.errores.append(m.text) if m.type == 'error' and 'GL' not in m.text else None)
    g.goto(url); g.wait_for_selector('html[data-app=lista]'); g.click(f'[data-v={idi}]')
    if tema == 'oscuro': g.evaluate("AT.Datos.guardar('tema','oscuro')"); g.reload(); g.wait_for_selector('html[data-app=lista]')
    return c, g
def hasta(g, x, seg=60):
    for _ in range(seg * 5):
        try:
            if g.evaluate(x): return True
        except Exception: pass
        time.sleep(.2)
    raise AssertionError('no llegó: ' + x)
def ir(g, h): g.evaluate("h=>{location.hash='x';location.hash=h}", h); g.wait_for_timeout(120)
with sync_playwright() as p:
    b = navegador(p); d = copia(); s = servir(d.parent); U = f'http://127.0.0.1:{s.server_port}/AcaTur/'
    print('pantallas, idiomas, tamaños y temas')
    for w, h in () if 'rapida' in sys.argv else ((360, 640), (390, 800), (820, 1180), (1440, 900)):
        for idi in IDS:
            for tema in ('claro', 'oscuro'):
                c, g = pagina(b, U, idi, w, h, tema, sismo=True); q = f'{w} {idi} {tema}'
                g.evaluate('AT.app.ubicar(true)'); g.wait_for_timeout(250)
                for x in ('ahora', 'guia', 'crucero', 'util'):
                    ir(g, x)
                    if x == 'util': g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
                    r = g.evaluate(DESBORDE); v(not r, f'{q} {x} {r}'); r = g.evaluate(RESTO); v(not r, f'{q} {x} texto {r}')
                ir(g, 'crucero'); g.click('form[data-f=crucero] .uno.todo'); g.wait_for_selector('ol.ruta'); r = g.evaluate(DESBORDE); v(not r, f'{q} plan {r}')
                ir(g, 'mapa'); g.click('#b-lista'); r = g.evaluate(DESBORDE); v(not r, f'{q} lista {r}'); g.click('[data-c=comer]'); g.wait_for_timeout(150); r = g.evaluate(DESBORDE); v(not r, f'{q} comer {r}'); y = g.evaluate("document.querySelector('#listado').scrollTop=0,document.querySelector('#listado li').getBoundingClientRect().top-document.querySelector('.sobre').getBoundingClientRect().bottom"); v(y >= -2, f'{q} lista tapada {y}')
                for x in ('quebrada', 'catedral', 'aeropuerto', 'caleta', 'zibu', 'baby-o', 'hospital-santa-lucia', 'restaurante-mar-de-noche', 'museo-naval', 'marinabus'):
                    g.evaluate('x=>AT.app.ficha(x)', x); r = g.evaluate(DESBORDE); v(not r, f'{q} ficha {x} {r}'); v(not g.evaluate(RESTO), f'{q} ficha texto')
                g.click('.x'); g.click('#barra .sos'); r = g.evaluate(DESBORDE); v(not r, f'{q} sos {r}'); v(g.get_attribute('.grande', 'href') == 'tel:911', q + ' 911'); g.click('.x')
                ir(g, 'guia')
                for k in ('ej1', 'ej2', 'ej3', 'ej4', 'ej5'):
                    t = g.evaluate('k=>AT.t(k)', k); g.fill('#di', t); g.press('#di', 'Enter'); g.wait_for_timeout(40); v(g.evaluate('AT.app.charla.at(-1).intencion') != 'nose', q + ' ' + t); v(g.evaluate('AT.app.charla.at(-1).idioma') == idi, q + ' idioma ' + t)
                r = g.evaluate(DESBORDE); v(not r, f'{q} charla {r}'); v(not g.errores, f'{q} consola {g.errores[:2]}'); c.close()
        print(' ', w, ok, 'bien', mal, 'mal')
    print('mapa')
    for tema in ('claro', 'oscuro'):
        for idi in ('es', 'zh'):
            c, g = pagina(b, U, idi, tema=tema); ir(g, 'mapa'); g.wait_for_selector('html[data-mapa=listo]', timeout=30000); g.wait_for_timeout(1500)
            v(g.evaluate("AT.Mapa.instancia().queryRenderedFeatures({layers:['lugares']}).length") > 3, 'marcadores'); v(g.evaluate("AT.Mapa.instancia().querySourceFeatures('base',{sourceLayer:'roads'}).length") > 50, 'calles')
            g.fill('#q', 'farmacia'); g.wait_for_timeout(500); v(g.evaluate('AT.Mapa.filtrar().length') >= 6, 'buscar'); g.click('[data-a=limpiar]'); g.click('[data-c=salud]'); v(g.evaluate("AT.Mapa.filtrar().every(x=>x.l.cat==='salud')"), 'filtro'); g.click('[data-c=comer]'); g.wait_for_timeout(1500); n = g.evaluate("AT.Mapa.instancia().queryRenderedFeatures({layers:['puntos']}).length"); v(n > 150, f'puntos {n}'); g.click('[data-s=pozole]'); v(g.evaluate("AT.Mapa.filtrar().length>5&&AT.Mapa.filtrar().every(x=>x.l.s==='pozole')"), 'tipo'); g.fill('#q', 'Costera mariscos'); g.wait_for_timeout(400); v(g.evaluate('AT.Mapa.filtrar().length') > 5, 'busca por calle'); g.click('#b-lista'); v('google.com/maps/search' in g.get_attribute('#sub a', 'href'), 'google en lista'); g.click('#b-lista'); g.click('[data-a=limpiar]')
            ir(g, 'mapa-condesa'); g.wait_for_selector('html[data-mapa=listo]'); v(abs(g.evaluate('AT.Mapa.instancia().getCenter().lng') + 99.86828) < .001, 'centra'); g.fill('#q', 'zzzz'); g.wait_for_timeout(300); g.click('#b-lista'); v(g.evaluate("document.querySelector('#listado').innerText.includes(AT.t('nada'))"), 'vacío')
            v(not g.errores, f'consola {g.errores[:2]}'); c.close()
    print('permisos y bordes')
    c, g = pagina(b, U, ubi=None); g.click('[data-a=ubicar]'); g.wait_for_timeout(500); v('Zócalo' in g.inner_text('main'), 'sin permiso'); g.click('#barra .sos'); v(not g.query_selector('.dilo'), 'sos sin ubicación no inventa'); c.close()
    c, g = pagina(b, U, ubi=(19.43, -99.13)); g.click('[data-a=ubicar]'); g.wait_for_timeout(400); v('lejos' in g.inner_text('main'), 'lejos'); c.close()
    c, g = pagina(b, U); g.evaluate("AT.app.preguntar('<img src=x onerror=alert(1)>')"); g.wait_for_timeout(200); v(not g.query_selector('#charla img'), 'inyección'); v('<img' in g.inner_text('.yo-dije'), 'se ve como texto')
    ir(g, 'ahora'); v(len(g.query_selector_all('#vista .local .liga')) == 2, 'aviso de playas'); g.click('.local .liga'); v('Cofepris' in g.inner_text('#hoja'), 'aviso en ficha'); g.click('.x'); g.click('[data-a=ver-cat]'); g.wait_for_timeout(300); v(g.evaluate("AT.Mapa.cat==='comer'&&location.hash==='#mapa'"), 'ver comida')
    g.evaluate("AT.app.ficha('zibu')"); v(g.get_attribute('#hoja a[href^=tel]', 'href') == 'tel:+527444496202' and 'Rappi' in g.inner_text('#hoja') and not g.query_selector('iframe'), 'ficha de comida'); g.evaluate("AT.CONFIG.google='x';AT.app.ficha('zibu')"); v('embed/v1/place' in g.get_attribute('iframe', 'src'), 'Google con llave'); g.evaluate("AT.CONFIG.google='';AT.E.cerrar()"); g.errores.clear()
    ir(g, 'crucero'); g.select_option('#barco', index=1); a = g.evaluate("AT.app.datos.cruceros.l.filter(x=>x[0]>=AT.U.fechaLocal())[0]"); v(g.input_value('#dia') == a[0] and g.input_value('#limite') == f'{int(a[3][:2]) - 1:02}:{a[3][3:]}', 'barco llena datos')
    g.click('form .uno.todo'); v(a[1] in g.inner_text('#reloj'), 'barco en plan'); g.reload(); g.wait_for_selector('ol.ruta'); v(True, 'plan se conserva')
    with g.expect_download() as e: g.click('[data-a=ics]')
    v(b'BEGIN:VALARM' in pathlib.Path(e.value.path()).read_bytes(), 'ics'); g.click('[data-a=cr-borrar]'); v(g.is_visible('#limite'), 'borrar plan')
    g.fill('#dia', g.evaluate('AT.U.fechaLocal()')); g.fill('#desde', '10:00'); g.fill('#limite', '10:30'); g.click('form .uno.todo'); v(not g.query_selector('ol.ruta'), 'sin tiempo no hay ruta')
    ir(g, 'lugar-zocalo'); g.click('[data-a=guardar]'); g.reload(); g.wait_for_selector('html[data-app=lista]'); v(g.evaluate("AT.app.guardados.has('zocalo')"), 'guardado'); g.click('.x'); g.click('[data-a=mirador]'); g.wait_for_timeout(200); r0 = g.evaluate('AT.Mirador.rumbo()'); g.keyboard.press('ArrowRight'); v(abs(g.evaluate('AT.Mirador.rumbo()') - r0) > 5, 'mirador gira')
    n = g.evaluate("(async()=>{const a=(alpha)=>dispatchEvent(Object.assign(new Event('deviceorientationabsolute'),{absolute:true,alpha}));const b=document.querySelector('[data-m=brujula]');if(b){DeviceOrientationEvent.requestPermission=async()=>'granted';b.click();await new Promise(r=>setTimeout(r,50))}for(let i=0;i<40;i++)a(270);return AT.Mirador.rumbo()})()"); v(abs(n - 90) < 2, f'brújula {n}'); g.keyboard.press('Escape'); v(not g.evaluate("document.querySelector('#lookout').open"), 'cierra'); v(not g.errores, f'consola {g.errores[:2]}'); c.close()
    print('sin conexión y actualizaciones')
    c, g = pagina(b, U, sw='allow'); g.wait_for_selector('html[data-offline=listo]', timeout=60000); g.evaluate('AT.app.ubicar(true)'); g.wait_for_timeout(300); c.set_offline(True); s.shutdown(); s.server_close()
    g.reload(); g.wait_for_selector('html[data-app=lista]'); v('Sin conexión' in g.inner_text('#barra'), 'avisa sin red'); v('29°' in g.inner_text('#cielo'), 'último clima')
    g.evaluate("AT.app.ficha('zibu')"); g.click('#hoja a[href*="maps/search"]'); v('conexión' in g.inner_text('#aviso') and len(c.pages) == 1, 'Google sin red avisa'); g.click('.x')
    ir(g, 'mapa'); g.wait_for_selector('html[data-mapa=listo]', timeout=30000); g.wait_for_timeout(1200); v(g.evaluate("AT.Mapa.instancia().querySourceFeatures('base',{sourceLayer:'roads'}).length") > 50, 'mapa sin red')
    g.evaluate("AT.app.preguntar('playa tranquila')"); g.wait_for_timeout(200); v(len(g.query_selector_all('.resp .lugares li')) == 4, 'guía sin red'); g.evaluate('AT.app.revisar(true)'); g.wait_for_timeout(200); v('No hay conexión' in g.inner_text('#aviso'), 'revisar sin red')
    # Servidor de vuelta con datos nuevos (serie 3) y app 1.1.1
    F = d.parent / 'f'; shutil.copytree(RAIZ / 'fuente', F); t = (F / 'datos/datos.json').read_text('utf8'); (F / 'datos/datos.json').write_text(t.replace('"serie":2', '"serie":3').replace('corazón del Acapulco antiguo', 'corazón NUEVO del Acapulco antiguo'), 'utf8')
    subprocess.run(['node', str(F / 'herramientas/firmar.mjs'), 'datos', str(d / 'datos')], check=True, capture_output=True); s = servir(d.parent, int(U.split(':')[2].split('/')[0])); c.set_offline(False); g.wait_for_timeout(300); g.evaluate('AT.app.revisar(true)'); g.wait_for_selector('[data-a=act-si]'); v('KB' in g.inner_text('#hoja'), 'peso'); 
    g.click('[data-a=act-no]'); v(g.evaluate('AT.app.datos.serie') == 2, 'rechazar conserva datos'); g.evaluate('AT.app.revisar()'); g.wait_for_timeout(300); v(not g.evaluate("document.querySelector('#hoja').open"), 'no insiste')
    m = (d / 'datos/manifiesto.json').read_text(); (d / 'datos/manifiesto.json').write_text(m.replace('serie\\":3', 'serie\\":4')); g.evaluate('AT.app.revisar(true)'); g.wait_for_timeout(300); v('seguridad' in g.inner_text('#aviso') and g.evaluate('AT.app.datos.serie') == 2, 'firma alterada'); (d / 'datos/manifiesto.json').write_text(m)
    x = d / 'datos/datos-3.json'; o = x.read_text('utf8'); x.write_text(o + ' ', 'utf8'); g.evaluate('AT.app.revisar(true)'); g.wait_for_selector('[data-a=act-si]'); g.click('[data-a=act-si]'); g.wait_for_timeout(400); v('seguridad' in g.inner_text('#aviso') and g.evaluate('AT.app.datos.serie') == 2, 'datos alterados'); x.write_text(o, 'utf8')
    g.evaluate('AT.app.revisar(true)'); g.wait_for_selector('[data-a=act-si]'); g.click('[data-a=act-si]'); hasta(g, 'AT.app.datos.serie===3'); v('NUEVO' in g.evaluate("AT.app.lugar('zocalo').d.es"), 'datos aplicados')
    q = F / 'js/00_config.js'; q.write_text(q.read_text('utf8').replace("version: '1.1.0'", "version: '1.1.1'"), 'utf8'); subprocess.run(['python3', str(F / 'construir.py'), str(d)], check=True, capture_output=True)
    g.reload(); g.wait_for_selector('html[data-app=lista]'); g.wait_for_selector('[data-a=act-si]', timeout=15000); v(g.evaluate('AT.CONFIG.version') == '1.1.0', 'app vieja hasta aceptar'); v(re.search(r'\b\d{1,2} KB', g.inner_text('#hoja')) is not None, 'solo pesa lo cambiado: ' + g.inner_text('#hoja')[-60:]); g.click('[data-a=act-no]')
    g.wait_for_timeout(1500); g.reload(); g.wait_for_selector('html[data-app=lista]'); g.wait_for_timeout(500); g.reload(); g.wait_for_selector('html[data-app=lista]'); v(g.evaluate('AT.CONFIG.version') == '1.1.0', 'rechazar conserva la app')
    c.set_offline(True); g.reload(); g.wait_for_selector('html[data-app=lista]'); v(g.evaluate('AT.CONFIG.version') == '1.1.0', 'rechazada y sin red funciona'); c.set_offline(False)
    g.evaluate('AT.app.revisar(true)'); g.wait_for_selector('[data-a=act-si]'); g.click('[data-a=act-si]'); hasta(g, "globalThis.AT?.CONFIG.version==='1.1.1'&&document.documentElement.dataset.app==='lista'"); v(True, 'app aplicada'); v(g.evaluate('AT.app.datos.serie') == 3, 'datos se conservan'); v(len(g.evaluate("caches.keys().then(k=>k.filter(x=>x.includes('app-')))")) == 1, 'borra la vieja')
    c.set_offline(True); g.reload(); g.wait_for_selector('html[data-app=lista]'); v(g.evaluate('AT.CONFIG.version') == '1.1.1', 'nueva sin red'); c.close(); b.close()
print(f'{ok} bien, {mal} mal'); sys.exit(bool(mal))
