"""Assembla index.html (file unico) da src/app.html e dalle librerie in node_modules.
Uso: npm install && python3 build.py"""
import re, json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
NM = os.path.join(ROOT, 'node_modules')
rd = lambda *p: open(os.path.join(*p), encoding='utf-8').read()
s = rd(ROOT, 'src', 'app.html')
names = set(re.findall(r"(?:svgIcon\(|data-ic=\"|ic:')([a-z0-9-]+)", s))
names |= {'camera', 'grip-vertical', 'loader', 'pause', 'play'}
icons = {}
for n in sorted(names):
    p = os.path.join(NM, 'lucide-static', 'icons', n + '.svg')
    if os.path.exists(p):
        icons[n] = re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', rd(p), re.S).group(1)).strip()
rep = {
    '{{MAPLIBRE_CSS}}': rd(NM, 'maplibre-gl', 'dist', 'maplibre-gl.css'),
    '{{MAPLIBRE_JS}}':  rd(NM, 'maplibre-gl', 'dist', 'maplibre-gl.js'),
    '{{THREE_JS}}':     rd(NM, 'three', 'build', 'three.min.js'),
    '{{MUXER_JS}}':     rd(NM, 'mp4-muxer', 'build', 'mp4-muxer.js'),
    '{{ICONS_JSON}}':   json.dumps(icons),
}
for k, v in rep.items():
    assert k in s, k
    s = s.replace(k, v)
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(s)
print('index.html:', len(s) // 1024, 'KB,', len(icons), 'icone')
