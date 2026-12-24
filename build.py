"""Assembla index.html (file unico) da src/app.html e dalle librerie in node_modules.
Uso: npm install && python3 build.py"""
import re, json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
NM = os.path.join(ROOT, 'node_modules')
rd = lambda *p: open(os.path.join(*p), encoding='utf-8').read()
s = rd(ROOT, 'src', 'app.html')
names = set(re.findall(r"(?:svgIcon\(|data-ic=\"|ic:')([a-z0-9-]+)", s))
names |= {'check','copy','pencil','search','globe','ellipsis-vertical','maximize-2','minimize-2','chevron-up','chevron-down','share-2','play','pause','loader','grip-vertical','camera','trash-2','route','plane','car','motorbike','bus','train-front','ship','bike','footprints','navigation','map'}
icons = {}
for n in sorted(names):
    p = os.path.join(NM, 'lucide-static', 'icons', n + '.svg')
    if os.path.exists(p):
        icons[n] = re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', rd(p), re.S).group(1)).strip()

def airports_str(path):
    import json as _j
    L=_j.load(open(path,encoding='utf-8'))
    out=[]
    for a in L:
        c=a.get('iata_code') or ''
        if len(c)==3 and a.get('type') in ('large_airport','medium_airport') and a.get('scheduled_service') in ('yes',True):
            out.append('%s,%.4f,%.4f,%s,%s'%(c,float(a['latitude_deg']),float(a['longitude_deg']),'L' if a['type']=='large_airport' else 'M',a.get('iso_country') or ''))
    return ';'.join(out)

import base64 as _b64
FLAGDIR=os.path.join(ROOT,'src','assets','')
rep = {
    '{{I18N_JSON}}':   open(os.path.join(ROOT,'src','assets','i18n.json'),encoding='utf-8').read(),
    '{{FLAGS_PNG}}':   _b64.b64encode(open(FLAGDIR+'flags.png','rb').read()).decode(),
    '{{FLAGS_JSON}}':  open(FLAGDIR+'flags.json').read(),
    '{{AIRPORTS}}':     airports_str(os.path.join(NM, 'airports-json', 'data', 'airports.json')),
    '{{MAPLIBRE_CSS}}': rd(NM, 'maplibre-gl', 'dist', 'maplibre-gl.css'),
    '{{MAPLIBRE_JS}}':  rd(NM, 'maplibre-gl', 'dist', 'maplibre-gl.js'),
    '{{THREE_JS}}':     rd(NM, 'three', 'build', 'three.min.js'),
    '{{MUXER_JS}}':     rd(NM, 'mp4-muxer', 'build', 'mp4-muxer.js'),
    '{{ICONS_JSON}}':   json.dumps(icons),
}
for k, v in rep.items():
    assert k in s, k
    s = s.replace(k, v)
# numero di build: cambia solo se cambia il contenuto, e finisce sia nella pagina sia nel service worker
import hashlib
sw = rd(ROOT, 'src', 'sw.js')
BUILD = hashlib.sha256((s + sw).encode()).hexdigest()[:10]
assert '{{BUILD}}' in s
s = s.replace('{{BUILD}}', BUILD)
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(s)
open(os.path.join(ROOT, 'sw.js'), 'w', encoding='utf-8').write(sw.replace('{{BUILD}}', BUILD))
print('build', BUILD, '- index.html:', len(s) // 1024, 'KB,', len(icons), 'icone')
