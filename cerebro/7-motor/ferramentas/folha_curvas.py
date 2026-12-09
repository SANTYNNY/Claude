#!/usr/bin/env python3
"""Desenha as curvas V01–V17 de curvas.js no mesmo layout do estudo (cerebro/3-movimento/curvas-velocidade-estudo.webp)
para conferir forma por forma. Uso: python3 folha_curvas.py  -> cerebro/3-movimento/curvas-implementadas.png"""
import json, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
AQUI = pathlib.Path(__file__).resolve().parent
js = """const C=require(%s);const o={};for(const[k,c]of Object.entries(C)){const v=[],p=[];for(let i=0;i<=300;i++){v.push(c.vel(i/300));p.push(c.f(i/300))}
const m=v.reduce((a,b)=>a+b)/v.length,x=Math.max(...v);o[k]={n:c.n,v,p,pico:+(v.indexOf(x)/300).toFixed(2),pm:+(x/m).toFixed(1)}}console.log(JSON.stringify(o))""" % json.dumps(str(AQUI / 'curvas.js'))
D = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1, f2 = ImageFont.truetype(F, 26), ImageFont.truetype(F, 15)
im = Image.new('RGB', (1920, 1080), '#0b0f1a'); d = ImageDraw.Draw(im); cw, ch = 282, 272
pos = [(55 + i * 306, 44) for i in range(6)] + [(55 + i * 306, 340) for i in range(6)] + [(208 + i * 306, 636) for i in range(5)]
for k, (x, y) in zip(sorted(D), pos):
    o = D[k]; d.rounded_rectangle([x, y, x + cw, y + ch], 14, outline='#22304d', fill='#0e1424', width=2)
    d.text((x + 16, y + 14), k[1:], fill='#cfe0ff', font=f1); d.text((x + 70, y + 20), o['n'][4:][:26], fill='#7f8db0', font=f2)
    x0, x1, yb, yt = x + 18, x + cw - 18, y + ch - 40, y + 62
    d.line([x0, yb, x1, yb], fill='#3a4560', width=1); vm = max(o['v'])
    P = [(x0 + (x1 - x0) * i / 300, yb - (yb - yt) * (v / vm)) for i, v in enumerate(o['v'])]
    if abs(o['v'][0]) > .02: P = [(x0, yb)] + P
    if abs(o['v'][-1]) > .02: P = P + [(x1, yb)]
    d.line([(x0 + (x1 - x0) * i / 300, yb - (yb - yt) * p) for i, p in enumerate(o['p'])], fill='#55606f', width=2)
    d.line(P, fill='#6fa0ff', width=4)
    d.text((x + 16, y + ch - 30), f"pico {o['pico']}  pico/média {o['pm']}", fill='#7f8db0', font=f2)
d.text((55, 980), 'azul = velocidade (como no estudo)   cinza = posição resultante (0 → 1)', fill='#9fb0d0', font=f2)
im.save(AQUI.parent.parent / '3-movimento' / 'curvas-implementadas.png'); print('ok')
