#!/usr/bin/env python3
"""Arma el JSON del VIDEO de cada producto (Estudio IG → Importar diseño) a partir del JSON del carrusel.
Uso, parado en fema-recursos-3:  python3 _herramientas/video-json.py            (todos)
                                 python3 _herramientas/video-json.py cobranzas  (uno, después de rehacer su carrusel)
Deja <producto>/<producto>-video.json con dos videos editables: Reel/Story 1080x1920 y feed 1080x1350."""
import copy, glob, json, os, sys

def escena(s, i, n, alto):
    s = copy.deepcopy(s); d = (alto - 1350) // 2
    s['duracion'] = 4 if i in (0, n - 1) else 3.5
    s['tr'] = 'fundido'
    orden = 0
    for x in s.get('extras', []):
        if x.get('lleno'):                       # el fondo, de punta a punta y quieto
            x['alto'] = alto; x['h'] = alto; x['anim'] = {'in': 'ninguna'}; continue
        x['top'] = x.get('top', 0) + d; x['h'] = alto
        x['anim'] = {'in': 'aparecer' if x.get('img') == '@logo' else 'arriba', 'ret': round(min(.1 + orden * .12, 1.3), 2), 'vel': 1.4}
        orden += 1
    for p in s.get('pos', {}).values(): p['h'] = alto
    return s

def hacer(prod):
    j = json.load(open(f'{prod}/{prod}-carrusel.json', encoding='utf-8')); base = j['piezas'][0]; esc = base['escenas']
    nombre = base.get('titulo', prod).replace('Carrusel ', '')
    j['piezas'] = [{**{k: v for k, v in base.items() if k != 'escenas'}, 'titulo': f'Video {nombre} · {t}', 'grupo': 'reel', 'formato': f,
                    'escenas': [escena(s, i, len(esc), h) for i, s in enumerate(esc)]}
                   for t, f, h in (('Reel y Story', 'reel', 1920), ('Feed', 'feed', 1350))]
    json.dump(j, open(f'{prod}/{prod}-video.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

prods = sys.argv[1:] or sorted(os.path.dirname(p) for p in glob.glob('*/*-carrusel.json'))
for p in prods: hacer(p)
print(len(prods), 'listos')
