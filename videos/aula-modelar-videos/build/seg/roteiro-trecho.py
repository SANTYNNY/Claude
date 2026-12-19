"""Gera videos/aula-modelar-videos/roteiro.js (edição grid2) a partir das palavras (palavras.json).
Aula curta: exemplo na prática de modelar vídeos que deram certo no YouTube.
A gravação de tela do usuário (Meu Vídeo4.mp4) vira a cena L30 `gravacao`, sincronizada com a fala; as falas sem tela viram peças g_*.
Coordenadas de foco/marcas são da gravação (1920×1080)."""
import json, os, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
PAL = json.load(open(os.path.join(AQUI, 'palavras.json')))
norm = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn').strip('.,!?;:')
LEAD = .4
def W(palavra, depois=0.0, lead=LEAD, _tent=0):
    alvo = [norm(p) for p in palavra.split()]
    for i, p in enumerate(PAL):
        if p['s'] < depois: continue
        if all(i + k < len(PAL) and norm(PAL[i + k]['w']).startswith(a) for k, a in enumerate(alvo)):
            if _tent == 0 and p['s'] - depois > 12: print(f'AVISO âncora longe: {palavra!r} pedida em {depois} achada em {p["s"]}')
            return round(max(0, p['s'] - lead), 2)
    if _tent < 3:
        return W(palavra, depois - 4, lead, _tent + 1)
    raise ValueError(f'palavra não encontrada: {palavra} depois de {depois}')

PJ = '../videos/aula-modelar-videos/'
GRAV = dict(grav=PJ + 'build/grav', fps=30, n=4131, url='youtube.com/results?search_query=fugindo+da+policia+gta+6')
IMG = {k: PJ + f'imgs/capa-{k}.jpg' for k in 'abcd'}
C = []
N = [0]
def cena(t, tipo, ent=None, **k):
    N[0] += 1
    if ent is None: ent = 'corte' if N[0] % 3 == 0 else 'chicote'
    k['t'] = t; k['tipo'] = tipo; k['ent'] = ent; C.append(k); return t
def rel(t0, *ts): return [round(t - t0, 2) for t in ts]
def r(t, t0): return round(t - t0, 2)

# ---------------- ABERTURA E PESQUISA (0–15 s) ----------------
cena(0, 'g_frase', ent='corte', rotulo='exemplo na prática', txt='na <span class="g2-lima">prática</span>', tam=170)
t0 = W('pesquisei', 2); cena(t0, 'gravacao', **GRAV, etiqueta='PESQUISA NO YOUTUBE',
     foco=[{'t':.15,'x':820,'y':40,'s':2.2,'d':.8}],
     marcas=[{'t':.7,'x':505,'y':10,'w':640,'h':50,'rotulo':'o tema do vídeo','lado':'baixo'}])
t0 = W('canal de game', 5); cena(t0, 'g_icones', rotulo='exemplo', itens=[{'icone':'controle','nome':'canal de game'}], tam=260, em=[.15])
t0 = W('serve pra qualquer', 7); cena(t0, 'g_icones', rotulo='serve para qualquer nicho', itens=[{'icone':'controle','nome':'game'},{'icone':'bola','nome':'futebol'},{'icone':'cerebro','nome':'curiosidade'},{'icone':'mic','nome':'podcast'}],
                                       em=rel(t0, t0+.2, W('qualquer',8)+.3, W('nicho',9), W('nicho',9)+.4))
t0 = W('so to dando', 10); cena(t0, 'g_frase', txt='é só um <span class="g2-lima">exemplo</span>', tam=140, sub='nem tenho canal de game', emSub=r(W('nem tenho', 12), t0))

# ---------------- PRIMEIRO VÍDEO E O OUTRO CANAL (15–38 s) ----------------
t0 = W('aqui galera dei fuga', 14); cena(t0, 'gravacao', **GRAV, etiqueta='VÍDEO QUE DEU CERTO',
     foco=[{'t':.5,'x':800,'y':470,'s':1.55,'d':.9}, {'t':r(W('453', 19), t0)-.3,'x':900,'y':420,'s':1.9,'d':.7}],
     marcas=[{'t':r(W('estrelas', 16), t0),'ate':r(W('453', 19), t0)-.3,'x':846,'y':345,'w':420,'h':58,'rotulo':'o título','lado':'cima'},
             {'t':r(W('453', 19), t0),'x':842,'y':404,'w':132,'h':30,'rotulo':'453 mil views','lado':'baixo'}],
     fx=[{'tipo':'views','t':r(W('453', 19), t0)+.2,'de':0,'ate':453000,'x':960,'y':120,'dur':2.4}])
t0 = W('voce pode ver que tem', 23); cena(t0, 'gravacao', **GRAV, ent='corte', etiqueta='OUTRO CANAL, MESMO TEMA',
     foco=[{'t':.3,'x':800,'y':560,'s':1.3,'d':.8}, {'t':r(W('dei fuga na base', 31), t0)-.2,'x':820,'y':700,'s':1.75,'d':.8}],
     marcas=[{'t':r(W('flash', 29), t0),'ate':r(W('lipao', 30), t0),'x':846,'y':332,'w':310,'h':30,'rotulo':'um canal','lado':'baixo'},
             {'t':r(W('lipao', 30), t0),'ate':r(W('dei fuga na base', 31), t0),'x':846,'y':709,'w':300,'h':32,'rotulo':'outro canal','lado':'baixo'},
             {'t':r(W('dei fuga na base', 31), t0)+.4,'x':846,'y':595,'w':400,'h':66,'rotulo':'mesmo tema','lado':'cima'}])

# ---------------- TÍTULO, CAPA E ROTEIRO (38–74 s) ----------------
t0 = W('voces podem ver', 37); cena(t0, 'g_capas', rotulo='mesmo tema, título diferente',
     capas=[{'img':IMG['a'],'titulo':'Dei Fuga em 6 Estrelas da Polícia no GTA 6!','views':'453 mil views'},{'img':IMG['b'],'titulo':'GTA 6 - Dei FUGA na BASE MILITAR (6 ESTRELAS)','views':'1,1 mi de views'}],
     em=rel(t0, t0+.1, t0+.4), cw=640)
t0 = W('a capinha', 44); cena(t0, 'g_capas', rotulo='capa parecida · muda o ângulo', views=False, capas=[{'img':IMG['a']},{'img':IMG['b']}], em=rel(t0, t0+.1, t0+.3), cw=700,
     destaque=1, emDestaque=r(W('muda o angulo', 49), t0))
t0 = W('e isso que voces', 51); cena(t0, 'g_frase', txt='é isso que você <span class="g2-lima">precisa fazer</span>', tam=110)
t0 = W('e o video dele', 53); cena(t0, 'g_icones', rotulo='cada um tem o seu', itens=[{'icone':'roteiro','nome':'a história dele'},{'icone':'roteiro','nome':'o roteiro do outro canal'}],
                                    em=rel(t0, t0+.2, W('esse outro canal', 58)))
t0 = W('nada e copiado', 60); cena(t0, 'g_tag', pre='Nada é', itens=['copiado'], risca=.7, novo='tudo é construído novo', emNovo=r(W('construido', 62), t0))
t0 = W('porque o que chama', 63); cena(t0, 'g_icones', rotulo='o que faz a pessoa clicar', liga=True, itens=[{'icone':'titulo','nome':'título'},{'icone':'imagem','nome':'capinha'}],
                                      em=rel(t0, W('atencao', 64)+.2, W('capinha', 69)), destaque=None)
t0 = W('ele viu que', 70); cena(t0, 'g_trilha', rotulo='modelar', itens=['vídeo deu certo','modelou','vídeo novo'], em=rel(t0, t0+.2, W('modelou', 72), W('modelou', 72)+.7))

# ---------------- QUEM MODELOU QUEM (74–101 s) ----------------
t0 = W('esse video aqui o de baixo', 73); cena(t0, 'gravacao', **GRAV, etiqueta='QUEM MODELOU QUEM?',
     foco=[{'t':.3,'x':800,'y':720,'s':1.6,'d':.8}, {'t':r(W('esse outro aqui', 79), t0),'x':800,'y':330,'s':1.6,'d':.8}, {'t':r(W('mas esta quase', 81), t0),'x':820,'y':480,'s':1.2,'d':.8}],
     marcas=[{'t':r(W('um milhao', 78), t0),'ate':r(W('esse outro aqui', 79), t0),'x':842,'y':661,'w':126,'h':30,'rotulo':'bateu 1 milhão','lado':'baixo'},
             {'t':r(W('esse outro aqui', 79), t0)+.4,'ate':r(W('mas esta quase', 81), t0),'x':846,'y':215,'w':420,'h':64,'rotulo':'modelou','lado':'baixo'},
             {'t':r(W('mesmo tempo', 82), t0),'x':904,'y':283,'w':74,'h':22},
             {'t':r(W('mesmo tempo', 82), t0)+.1,'x':898,'y':661,'w':70,'h':22,'rotulo':'mesma época','lado':'baixo'}],
     fx=[{'tipo':'views','t':r(W('um milhao', 78), t0)+.1,'de':0,'ate':1100000,'fmt':'mi','x':960,'y':120,'dur':2.2}])
t0 = W('enfim', 85); cena(t0, 'gravacao', **GRAV, ent='corte', etiqueta='OUTRO ESTILO, MESMO PADRÃO',
     foco=[{'t':.2,'x':960,'y':560,'s':1.05,'d':.7}, {'t':r(W('fugida', 92), t0),'x':800,'y':440,'s':1.6,'d':.8}],
     marcas=[{'t':r(W('estilo do titulo', 96), t0),'ate':r(W('capinha dele', 98), t0),'x':846,'y':298,'w':420,'h':64,'rotulo':'estilo do título','lado':'baixo'},
             {'t':r(W('capinha dele', 98), t0)+.2,'x':331,'y':295,'w':495,'h':281,'rotulo':'capa mais diferente','lado':'baixo'}])
t0 = W('o youtube ele e isso', 100); cena(t0, 'g_frase', txt='o YouTube <span class="g2-lima">é isso</span>', tam=160)

# ---------------- O TERCEIRO CANAL E O PADRÃO DA CAPA (105–130 s) ----------------
tq = W('olha so a capinha', 115)
t0 = W('aqui tem um outro', 104); cena(t0, 'gravacao', **GRAV, etiqueta='O PADRÃO DA CAPA',
     foco=[{'t':.5,'x':820,'y':500,'s':1.35,'d':.9}, {'t':r(tq, t0),'x':578,'y':512,'s':2.15,'d':.9}],
     marcas=[{'t':r(W('outro canal', 108), t0),'ate':r(W('tres semanas', 110), t0),'x':846,'y':487,'w':320,'h':30,'rotulo':'outro canal','lado':'baixo'},
             {'t':r(W('tres semanas', 110), t0)+.3,'ate':r(W('dando fuga', 113), t0),'x':842,'y':439,'w':136,'h':24,'rotulo':'253 mil views','lado':'baixo'},
             {'t':r(W('dando fuga', 113), t0),'ate':r(tq, t0),'x':846,'y':374,'w':430,'h':66,'rotulo':'mesmo tema','lado':'cima'},
             {'t':r(W('estrelinha', 122), t0),'ate':r(W('cenario', 123), t0),'x':672,'y':376,'w':152,'h':28,'rotulo':'estrelinhas','lado':'cima'},
             {'t':r(W('cenario', 123), t0),'ate':r(W('fotinha', 126), t0),'x':430,'y':400,'w':390,'h':175,'rotulo':'cenário do jogo','lado':'baixo'},
             {'t':r(W('fotinha', 126), t0),'x':333,'y':378,'w':88,'h':108,'rotulo':'foto dele jogando','lado':'dir'}],
     fx=[{'tipo':'views','t':r(W('tres semanas', 110), t0)+.5,'de':0,'ate':253000,'x':960,'y':120,'dur':2.2}])

# ---------------- FECHO (130–138 s) ----------------
t0 = W('sempre existe', 129); cena(t0, 'g_frase', txt='sempre existe <span class="g2-lima">um outro lado</span>', tam=120)
t0 = W('voces so vao pegar', 133); cena(t0, 'g_trilha', rotulo='o que fazer', itens=['pegue o tema','faça do seu jeito'], em=rel(t0, t0+.2, W('da forma', 136)))

C.sort(key=lambda c: c['t'])
for a, b in zip(C, C[1:]):
    if b['t'] - a['t'] < 1.5: print('AVISO cena curta', a['t'], a['tipo'], '→', b['t'], b['tipo'])
for c in C:
    if isinstance(c.get('em'), list): c['em'] = [max(0, x) for x in c['em']]
fim = PAL[-1]['e']
dur = round(fim + 3.0, 2)
R = {'base': '../', 'edicao': 'grid2', 'audio': '../videos/aula-modelar-videos/audio/narracao.mp3', 'duracao': dur, 'cenas': C,
     'som': {'trilhas': [{'t':0,'nome':'animada','db':-16},{'t':W('pesquisei', 2)+1.5,'nome':'aula','db':-30,'xf':3.0},{'t':round(fim+.2,2),'nome':'animada','db':-12,'xf':1.2}],
             'cortes': [{'t':W('nada e copiado', 60),'dur':.7}],
             'sfx': []}}
open(os.path.join(AQUI, '..', 'roteiro.js'), 'w').write('// Gerado por build/roteiro.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
ds = [b['t'] - a['t'] for a, b in zip(C, C[1:])]
print(f'{len(C)} cenas em {dur:.0f} s; média {sum(ds)/len(ds):.1f} s; maiores:', sorted([(round(d,1), C[i]['t'], C[i]['tipo']) for i, d in enumerate(ds)], reverse=True)[:6])
print('chicotes:', sum(c['ent']=='chicote' for c in C), 'cortes:', sum(c['ent']=='corte' for c in C))
