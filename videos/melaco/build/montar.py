#!/usr/bin/env python3
"""Monta videos/melaco/index.html: blocos genéricos do motor (teste-astronautas)
+ elenco, cenários e motor próprios (src/) + ROTEIRO (build/roteiro.json)."""
import json, pathlib, re, sys
AQUI = pathlib.Path(__file__).resolve().parent
PROJ = AQUI.parent
BASE = (PROJ.parent / 'teste-astronautas' / 'index.html').read_text()

def bloco(a, b):
    i = BASE.index(a); j = BASE.index(b, i)
    return BASE[i:j]

setup = bloco('const T=THREE,PI=Math.PI;', '/* ================= TEXTURAS')
ruido = bloco('/* ruído de valor', '[[TX.grafite')
chars = bloco('/* ================= PERSONAGENS 2D', 'function buildWinChars')
trans = bloco('/* transições guiadas', 'let flashOn')
# gradação de cor (07-paleta: acabamento) somada ao borrão de movimento
assert "style.filter=bl>.4?'url(#mb)':'none'" in trans
trans = trans.replace("style.filter=bl>.4?'url(#mb)':'none'", "style.filter=GRADE+(bl>.4?' url(#mb)':'')")

def troca(s, a, b, n=1):
    assert s.count(a) == n, (a[:60], s.count(a))
    return s.replace(a, b)

setup = troca(setup, 'new T.PerspectiveCamera(40,9/16,0.05,300)', 'new T.PerspectiveCamera(40,9/16,0.05,700)')   # o céu (raio 400) precisa caber
setup = troca(setup, 'R.shadowMap.type=T.PCFSoftShadowMap;', 'R.shadowMap.type=T.PCFShadowMap;')               # sombra nítida (07-paleta D1)

# o CAST e o hair() vêm de src/personagens.js
chars = re.sub(r'/\* elenco original.*?\n', '', chars)
chars = re.sub(r'const CAST=\[.*?\];\n', '', chars, flags=re.S)
i = chars.index('function hair('); j = chars.index('/* rostos', i)
chars = chars[:i] + chars[j:]
chars = troca(chars, 'function drawProp(g,p,t){', 'function drawPropBase(g,p,t){')
chars = troca(chars, 'legs.forEach(l=>ln(g,l,LW));',
              'legs.forEach(l=>ln(g,l,LW));if(c.calca)legs.forEach(l=>{const a=l[0],b=[lp(l[0][0],l[1][0],.86),lp(l[0][1],l[1][1],.86)];ln(g,[a,b],30);g.strokeStyle=c.calca;g.lineWidth=16;g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke()});')

i = chars.index(' /* bandeira, crachá'); j = chars.index(' g.textAlign=\'left\';[0,1,2].forEach', i)
k = chars.index('\n', j)
chars = chars[:i] + ' peito(g,c,by);brilho(g,c,by);\n' + chars[k + 1:]
chars = troca(chars, 'face(g,c,hx,hy,t);', 'brilhoCab(g,hx,hy,hr);face(g,c,hx,hy,t);if(c.barba)barba(g,c,hx,hy);if(c.bigode)bigode(g,c,hx,hy);')
# urso: cabeça com cor própria, orelhas atrás e focinho (variação animal do molde)
chars = troca(chars, 'g.fillStyle=TOK.sombra;headPath(g,hx,hy,hr);g.fill();', 'if(c.orelhas)orelhas(g,c,hx,hy,hr);g.fillStyle=c.cabS||TOK.sombra;headPath(g,hx,hy,hr);g.fill();')
chars = troca(chars, 'g.fillStyle=TOK.cabeca;g.beginPath();g.ellipse(hx-hr*.08', 'g.fillStyle=c.cab||TOK.cabeca;g.beginPath();g.ellipse(hx-hr*.08')
chars = troca(chars, 'g.lineWidth=OLW/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();', 'g.lineWidth=OLW/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();if(c.focinho)focinho(g,c,hx,hy);')
i = chars.index(" if(c.hair==='chanel'&&c.exp!=='descolado')"); k = chars.index('\n', i)
chars = chars[:i] + ' if(c.oculos)pince(g,hx,hy);' + chars[k:]
chars = troca(chars, 'c.tr=(c.tr||0)+dt;c.et=(c.et||0)+dt;', 'c.tr=(c.tr||0)+dt;c.et=(c.et||0)+dt;if(c.quad){(c.cavalo?drawHorse:drawDog)(g,c,t,dt);return}')
chars = troca(chars, "if(c.pose==='parado'&&c.prop==='chave')", "if(false)")
# poses novas (04-movimentos: M09 segurar objeto; dirigindo e contando acrescentadas à biblioteca)
chars = troca(chars, "  case 'erguendo':",
  "  case 'dirigindo':o.arms=[];o.front=[[L,[206,482],[236,430+wave*.08]],[Rr,[306,482],[276,430-wave*.08]]];o.lean=.03;break;\n"
  "  case 'mala':o.arms=[down,[Rr,[366,520],[356,606]]];o.prop={k:'mala',x:356,y:606};break;\n"
  "  case 'contando':o.arms=[];o.front=[[L,[214,500],[246,452]],[Rr,[300,500],[268,452]]];o.prop={k:'notas',x:300,y:470};o.tilt=.06;break;\n"
  "  case 'erguendo':")

# ---- acabamento do traço (referências 06–13; 02-personagens "Traço e toon shading") ----
# tronco ~13% mais comprido: o quadril desce 28 px e as pernas encurtam para os pés ficarem no chão
chars = troca(chars, 'HP1=[[236,492],[276,492]]', 'HP1=[[236,520],[276,520]]')
chars = troca(chars, '(p[1]-HP0[i][1])*2.03]', '(p[1]-HP0[i][1])*1.842]')
chars = troca(chars, 'const BODY={cx:256,y:286,w:176,h:216};', 'const BODY={cx:256,y:286,w:176,h:246};')
chars = troca(chars, 'legs=[[[236,492],[226+s,798],[202+s,800]],[[276,492],[286-s,798],[310-s,800]]]', 'legs=[[[236,520],[226+s,798],[202+s,800]],[[276,520],[286-s,798],[310-s,800]]]')
chars = troca(chars, 'legs=[[[236,492],[212+s,768],[188+s,784]],[[276,492],[262-s,780],[240-s,798]]]', 'legs=[[[236,520],[212+s,768],[188+s,784]],[[276,520],[262-s,780],[240-s,798]]]')
# corpo: contorno de espessura variável + toon shading que segue a silhueta (luz do lado L2D.x)
chars = troca(chars, 'g.fillStyle=c.esc;beanPath(g,B.cx,by,B.w,B.h);g.fill();', 'traco(g,()=>beanPath(g,B.cx,by,B.w,B.h),1);g.fillStyle=toonS(c);beanPath(g,B.cx,by,B.w,B.h);g.fill();')
chars = troca(chars, 'g.beginPath();g.ellipse(B.cx-B.w*.16,by+B.h*.38,B.w*.58,B.h*.64,0,0,7);g.fill();g.restore();', 'beanPath(g,B.cx+L2D.x*B.w*.2,by-B.h*.07,B.w*.98,B.h);g.fill();g.restore();')
chars = troca(chars, 'g.lineWidth=OLW;g.strokeStyle=OL;beanPath(g,B.cx,by,B.w,B.h);g.stroke();', 'g.lineWidth=OLW*.7;g.strokeStyle=OL;beanPath(g,B.cx,by,B.w,B.h);g.stroke();')
# cabeça
chars = troca(chars, 'if(c.orelhas)orelhas(g,c,hx,hy,hr);g.fillStyle=c.cabS||TOK.sombra;', 'if(c.orelhas)orelhas(g,c,hx,hy,hr);traco(g,()=>headPath(g,hx,hy,hr),1/HS);g.fillStyle=c.cabS||TOK.sombra;')
chars = troca(chars, 'g.ellipse(hx-hr*.08,hy-hr*.14,hr*1.0,hr*.94,0,0,7)', 'g.ellipse(hx+L2D.x*hr*.2,hy-hr*.17,hr*1.02,hr*.98,0,0,7)')
chars = troca(chars, 'g.lineWidth=OLW/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();', 'g.lineWidth=OLW*.7/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();')
chars = troca(chars, 'function drawChar(g,c,t,dt=0){', """/* ===== acabamento do traço (referências 06–13) =====
   L2D.x: de que lado vem a luz na tela (-1 esquerda, 1 direita); clima.js atualiza pelo sol de cada plano.
   traco(): contorno de espessura variável. A silhueta é pintada de preto deslocada para o lado da sombra:
   o traço fica fino do lado da luz e grosso (cerca de 2,5x) do lado oposto e embaixo, como pincel.
   toonS(): cor da sombra do toon shading, puxada para o azul-violeta (não só escurecida). */
const L2D={x:-1};
function traco(g,f,k=1){const d=OLW*1.25*k;g.save();g.translate(-L2D.x*d,d*.9);g.fillStyle=OL;f();g.fill();g.restore()}
function toonS(c){if(c._ts&&c._tc===c.cor)return c._ts;const h=c.cor.replace('#','');let r=parseInt(h.slice(0,2),16)/255,gg=parseInt(h.slice(2,4),16)/255,b=parseInt(h.slice(4,6),16)/255;
 r=r*.66+.02;gg=gg*.66+.025;b=b*.72+.07;const x=v=>Math.round(Math.min(1,v)*255).toString(16).padStart(2,'0');c._tc=c.cor;return c._ts='#'+x(r)+x(gg)+x(b)}
function drawChar(g,c,t,dt=0){""")

# ---- estilo "cinema noturno" (clima.js, CINE): sombra suave em degradê e rim dourado; desligado fora do clima 'cinema' ----
chars = troca(chars, 'beanPath(g,B.cx+L2D.x*B.w*.2,by-B.h*.07,B.w*.98,B.h);g.fill();g.restore();', 'beanPath(g,B.cx+L2D.x*B.w*.2,by-B.h*.07,B.w*.98,B.h);g.fill();g.restore();if(typeof sombraSuave!=="undefined")sombraSuave(g,c,()=>beanPath(g,B.cx,by,B.w,B.h),B.cx,by,B.w,B.h);')
chars = troca(chars, 'g.lineWidth=OLW*.7;g.strokeStyle=OL;beanPath(g,B.cx,by,B.w,B.h);g.stroke();', 'g.lineWidth=OLW*.7;g.strokeStyle=OL;beanPath(g,B.cx,by,B.w,B.h);g.stroke();if(typeof rimLuz!=="undefined")rimLuz(g,()=>beanPath(g,B.cx,by,B.w,B.h),OLW*.8,[B.cx-B.w/2,by,B.w,B.h]);')
chars = troca(chars, 'g.ellipse(hx+L2D.x*hr*.2,hy-hr*.17,hr*1.02,hr*.98,0,0,7);g.fill();g.restore();', 'g.ellipse(hx+L2D.x*hr*.2,hy-hr*.17,hr*1.02,hr*.98,0,0,7);g.fill();g.restore();if(typeof sombraSuaveCab!=="undefined")sombraSuaveCab(g,c,hx,hy,hr);')
chars = troca(chars, 'g.lineWidth=OLW*.7/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();', 'g.lineWidth=OLW*.7/HS;g.strokeStyle=OL;headPath(g,hx,hy,hr);g.stroke();if(typeof rimLuz!=="undefined")rimLuz(g,()=>headPath(g,hx,hy,hr),OLW*.8/HS,[hx-hr,hy-hr,hr*2,hr*2]);')

src = lambda n: (PROJ / 'src' / n).read_text()
pers = src('personagens.js')
pers = troca(pers, "if(p.k==='papel'){", "if(p.k==='papel'){")
# drawProp novo encadeia no antigo
pers = re.sub(r"(function drawProp\(g,p,t\)\{)", r"\1", pers)
pers = pers.replace("g.restore();return}}\n/* figurantes", "g.restore();return}\n drawPropBase(g,p,t)}\n/* figurantes", 1)
assert 'drawPropBase(g,p,t)}' in pers

rot = json.loads((AQUI / 'roteiro.json').read_text())

HTML = '''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>A onda de melaço</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600;700&family=Montserrat:wght@900&display=swap" rel="stylesheet">
<style>
body{margin:0;background:#000;overflow:hidden}
.app{display:grid;place-items:center;min-height:100vh}
.mon{position:relative;height:100vh;aspect-ratio:9/16;background:#000;overflow:hidden}
.mon canvas{position:absolute;inset:0;width:100%!important;height:100%!important;display:block}
.cap{position:absolute;left:0;right:0;top:74%;transform:translateY(-50%);text-align:center;font-family:Montserrat,"Archivo Black",sans-serif;font-weight:900;color:#fff;font-size:5vh;-webkit-text-stroke:.17em #000;paint-order:stroke fill;text-shadow:0 .06em .1em #0009;pointer-events:none;padding:0 5%;letter-spacing:-.01em;white-space:nowrap}
.cap span{display:inline-block}
.tit{position:absolute;left:50%;top:6.5%;transform:translateX(-50%) scale(var(--s,1));background:#FFD21F;color:#141414;font-family:Montserrat,"Archivo Black",sans-serif;font-weight:900;font-size:3.1vh;line-height:1.12;text-align:center;padding:.45em .8em;border-radius:.35em;border:.16em solid #231819;box-shadow:0 .25em 0 #231819;white-space:nowrap;opacity:0;pointer-events:none;letter-spacing:-.01em}
.fade{opacity:0;pointer-events:none}
.pos{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;mix-blend-mode:screen}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}
</style></head><body>
<div class="app"><div class="mon" id="mon"><canvas class="fade" id="fade"></canvas><canvas class="pos" id="bloomA" style="filter:blur(.55vh);opacity:.7"></canvas><canvas class="pos" id="bloomB" style="filter:blur(2.2vh);opacity:.75"></canvas><canvas class="pos" id="grao" style="opacity:.055;mix-blend-mode:overlay"></canvas><div class="tit" id="tit"></div><div class="cap" id="cap"></div><svg width="0" height="0" style="position:absolute"><filter id="mb" x="-10%" y="0" width="120%" height="100%"><feGaussianBlur id="mbg" stdDeviation="0 0"/></filter></svg><div class="flash" id="flash"></div></div></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
{
const mon=document.getElementById('mon'),capEl=document.getElementById('cap'),flashEl=document.getElementById('flash');
''' + setup + (PROJ.parent.parent / 'cerebro' / '7-motor' / 'ferramentas' / 'curvas.js').read_text().replace("if(typeof module!=='undefined')module.exports=globalThis.VEL_CURVAS;",'') + '\naplicaCurvas(CV);\n' + ruido + chars + '\n' + pers + '\n' + src('cenarios.js') + '\n' + trans + '\n' + src('acabamento.js') + '\n' + src('motor.js').replace('R.render(S,cam);posFx();','realceRender();') + '\n' + src('realce.js') + '\n' + src('fundo-realista.js') + '\n' + src('texturas-reais.js') + '\n' + src('realismo-foto.js') + '\n' + src('acoes-corpo.js') + '\n' + src('clima.js') + '\n' + src('vida.js') + '\n' + src('melaco.js') + '\n' + src('cenario-tecnicas.js') + '''
const ROTEIRO=''' + json.dumps(rot, ensure_ascii=False) + ''';
window.__ROT=ROTEIRO;window.__kit=()=>({CAST,EXPS,POSES,drawChar,CW,CH});
setEnv('rua','noite');CAMS={p:[0,2,8],l:[0,1.5,0],c:'pico'};loop();
}
</script>
</body></html>
'''
(PROJ / 'index.html').write_text(HTML)
print('ok', len(HTML), 'bytes,', len(rot), 'planos')
# técnica 25 (tree shaking): tira texturas e partes do three.js que a cena não usa (SEM_TREESHAKE=1 desliga)
import os, subprocess as _sp
if not os.environ.get('SEM_TREESHAKE'):
    _sp.run(['python3', str(PROJ.parent.parent / 'cerebro' / '7-motor' / 'ferramentas' / 'tree_shaking.py'), str(PROJ / 'index.html')], check=True)
