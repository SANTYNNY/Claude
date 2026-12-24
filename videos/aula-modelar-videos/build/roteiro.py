"""Gera videos/aula-modelar-videos/roteiro.js (edição grid1) a partir das palavras (palavras.json) do áudio completo (meu_áudio2.mp3).
Aula: as regras do YouTube, perder a monetização, modelar × copiar, strikes e inscritos comprados.
De 192,24 s a 329,8 s o áudio é o mesmo do vídeo do usuário (Meu Vídeo4.mp4): ali entra a gravação de tela (cena L30 `gravacao`, ofs −192,24).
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

OFS = -192.24   # tempo da gravação = tempo da aula − 192,24 s (achado por correlação do áudio)
PJ = '../videos/aula-modelar-videos/'
GRAV = dict(grav=PJ + 'build/grav', fps=30, n=4131, ofs=OFS, url='youtube.com/results?search_query=fugindo+da+policia+gta+6')
IMG = {k: PJ + f'imgs/capa-{k}.jpg' for k in 'abcd'}
CAP = json.load(open(os.path.join(AQUI, '..', '..', '..', 'cerebro-aula', 'capas', 'capas.json')))
F = {os.path.basename(c['arquivo'])[:-4]: c['arquivo'] for c in CAP['futebol']}
K = {os.path.basename(c['arquivo'])[:-4]: c['arquivo'] for c in CAP['curiosidade']}
VF = [{'titulo':'Quem é Yamal?','canal':'Seu canal','views':1.2,'quando':'há 2 semanas','img':F['quem-e-yamal']},
      {'titulo':'O fim do City?','canal':'Seu canal','views':.84,'quando':'há 3 semanas','img':F['o-fim-do-city']},
      {'titulo':'A briga feia no vestiário','canal':'Seu canal','views':.51,'quando':'há 1 mês','img':F['briga-feia']},
      {'titulo':'Grêmio e Inter na Série B','canal':'Seu canal','views':.43,'quando':'há 1 mês','img':F['serie-b-gremio-inter']}]
VK = [{'titulo':'Orkut: o renascimento?','canal':'Seu canal','views':1.4,'quando':'há 1 semana','img':K['orkut-renascimento']},
      {'titulo':'A crise bilionária do banco','canal':'Seu canal','views':.9,'quando':'há 2 semanas','img':K['crise-bilionaria-banco']},
      {'titulo':'Desabou: a queda da marca','canal':'Seu canal','views':1.1,'quando':'há 3 semanas','img':K['desabou-puma']},
      {'titulo':'O pior filme da Marvel','canal':'Seu canal','views':.77,'quando':'há 1 mês','img':K['pior-filme-marvel']}]
C = []
N = [0]
TELA = {'ytstudio','ytcanal','ytvideo','editor','gravacao','calendario','viewsgrana','youtube','caderno','mesa3d'}
CICLO = ['subir','feixe']
def cena(t, tipo, ent=None, **k):
    """grid1: entradas subir/feixe/lado (as que o comparador mede como transição visível; zoom quase não aparece no fundo azul)"""
    N[0] += 1
    if ent is None: ent = ('subir' if N[0] % 2 else 'feixe') if tipo in TELA else CICLO[N[0] % len(CICLO)]
    k['t'] = t; k['tipo'] = tipo; k['ent'] = ent; C.append(k); return t
def rel(t0, *ts): return [round(t - t0, 2) for t in ts]
def r(t, t0): return round(t - t0, 2)

# ---------------- GANCHO (0–48 s) ----------------
cena(0, 'ytstudio', ent='corte', canal='Seu canal',
     itens=[{'rotulo':'Inscritos','atual':1000,'meta':1000,'unid':'inscritos'},{'rotulo':'Horas de exibição públicas (12 meses)','atual':4000,'meta':4000,'unid':'horas assistidas'}],
     em=[.2,.5], aviso={'t':r(W('seu canal', 4), 0),'txt':'Seu canal não está mais qualificado para monetização','vermelho':True})
t0 = W('seria meses', 8); cena(t0, 'icones', titulo='Tudo perdido', itens=[{'icone':'calendario','rotulo':'Meses de trabalho'},{'icone':'filme','rotulo':'Centenas de vídeos'},{'icone':'dinheiro','rotulo':'Monetização','selo':'x','emSelo':r(W('perdido', 13), t0)}],
                                em=rel(t0, t0+.2, W('centenas', 10), W('monetizacao do canal', 11)))
t0 = W('isso acontece', 14); cena(t0, 'palavra', texto='TODO DIA', sub='e às vezes o criador nem sabe o que fez de errado')
t0 = W('as vezes ele copiou', 20); cena(t0, 'icones', titulo='O que derruba um canal', itens=[{'icone':'roteiro','rotulo':'Roteiro copiado','selo':'x'},{'icone':'musica','rotulo':'Música sem permissão','selo':'x'},{'icone':'copia','rotulo':'20 vídeos iguais','selo':'x'}],
                                     em=rel(t0, t0+.3, W('usou musica', 23), W('ou postou', 25)))
t0 = W('e o que eu quero', 28); cena(t0, 'palavra', texto='ARMADILHAS', sub='para você não cair nelas')
t0 = W('ao final dessa aula', 36); cena(t0, 'checklist', titulo='Nesta aula', itens=['Os tipos de regras do YouTube','O que acontece quando você quebra cada uma','A diferença entre modelar e copiar'],
                                       em=rel(t0, t0+.3, W('o que acontece', 40), W('a diferenca', 42)))
t0 = W('so para que voces', 47); cena(t0, 'numero', icone='youtube', rotulo='Meus canais', de=0, ate=2, dur=.7, acima='eu já perdi', abaixo='canais monetizados')

# ---------------- CANAL 1: CORTES (52–119 s) ----------------
t0 = W('primeiro canal', 52); cena(t0, 'ytcanal', canal='Leves Motivação', handle='levesmotivacao', inscritos='70 mil inscritos', nvideos='480 vídeos', paleta=4, logo=1, itens=VK[:4])
t0 = W('eu postava cortes', 60); cena(t0, 'icones', titulo='O que eu postava', itens=[{'icone':'tesoura','rotulo':'Cortes'},{'icone':'filme','rotulo':'Filmes'},{'icone':'play','rotulo':'Séries'}],
                                      em=rel(t0, t0+.2, W('filmes', 61), W('series', 62)))
t0 = W('varios pedacinhos', 65); cena(t0, 'editor', clipes=[{'video':'videos-usuario/disruptivo/surfe-onda.mp4'},{'video':'videos-usuario/disruptivo/praia-por-do-sol.mp4'},{'video':'videos-usuario/disruptivo/premiacao-surfe.mp4'},{'video':'videos-usuario/disruptivo/fabrica.mp4'}], em=[.5,1.2,1.9,2.6])
t0 = W('so que chegou', 69); cena(t0, 'palavra', texto='REGRADO', sub='o YouTube ficou mais rígido')
t0 = W('eu comecei a pegar', 80); cena(t0, 'editor', clipes=[{'video':'videos-usuario/canetando/gol-rede.mp4'},{'video':'videos-usuario/canetando/reporter-estadio.mp4'},{'video':'videos-usuario/disruptivo/navio-container.mp4'}],
                                        em=rel(t0, W('trechos', 81)+.3, W('outros canais', 83), W('juntar', 84)), relogio={'de':0,'ate':1,'suf':' min','ini':.5,'dur':2.5})
t0 = W('para mim conseguir', 86); cena(t0, 'logo', icone='raio', nome='Bem mais rápido', sub='só que com conteúdo dos outros')
t0 = W('pegava musicas', 90); cena(t0, 'icones', titulo='E a música', itens=[{'icone':'musica','rotulo':'Música do YouTube'},{'icone':'lupa','rotulo':'Sem pesquisar se podia','selo':'x','emSelo':r(W('podia usar', 94), t0)}], setas=True,
                                     em=rel(t0, t0+.2, W('sem pesquisar', 93)))
t0 = W('enfim no final', 95); cena(t0, 'logo', icone='dinheiro', nome='Monetização perdida', sub='canal 1')
t0 = W('eu estou dando um exemplo', 103); cena(t0, 'palavra', texto='JÁ PASSEI', sub='por isso, e não é nada legal')
t0 = W('voce fica ali', 108); cena(t0, 'fluxo', itens=[{'icone':'estrela','rotulo':'Expectativa'},{'icone':'raio','rotulo':'Energia no conteúdo'},{'icone':'x','rotulo':'Perde a monetização'}],
                                  em=rel(t0, t0+.2, W('muita energia', 113), W('depois perde', 116)))

# ---------------- CANAL 2: FUTEBOL (119–140 s) ----------------
t0 = W('e depois eu perdi', 118); cena(t0, 'ytcanal', canal='Resenha FC', handle='resenhafc', inscritos='38 mil inscritos', nvideos='210 vídeos', paleta=2, logo=3, itens=VF[:4])
t0 = W('e ai depois eu comecei', 128); cena(t0, 'icones', titulo='O erro', setas=True, itens=[{'icone':'camera','rotulo':'Baixado do Instagram','selo':'x','emSelo':r(W('baixados', 132), t0)+.4},{'icone':'shorts','rotulo':'Postado no Shorts'}],
                                            em=rel(t0, t0+.2, W('jogar no shorts', 135)))
t0 = W('e ai eu terminei', 137); cena(t0, 'logo', icone='dinheiro', nome='Perdi de novo', sub='canal 2')

# ---------------- LEVE A SÉRIO (140–192 s) ----------------
t0 = W('entao galera tem que', 139); cena(t0, 'palavra', texto='ESPERTO', sub='não é só postar vídeo')
t0 = W('se voce realmente', 146); cena(t0, 'icones', titulo='Quer ganhar dinheiro?', itens=[{'icone':'equipe','rotulo':'Leve a sério'},{'icone':'engrenagem','rotulo':'Como um trabalho','sub':'nada de qualquer jeito'}],
                                       em=rel(t0, t0+.2, W('como se fosse', 150)))
t0 = W('entao e um ponto', 154); cena(t0, 'icones', titulo='Vale para os dois', itens=[{'icone':'ok','rotulo':'Já monetizado'},{'icone':'relogio','rotulo':'Antes de monetizar'}], em=rel(t0, t0+.2, W('ou antes', 160)))
t0 = W('porque voce pode', 162); cena(t0, 'fluxo', itens=[{'icone':'usuario','rotulo':'Canal novo'},{'icone':'foguete','rotulo':'Vídeo estoura'},{'icone':'dinheiro','rotulo':'Pede monetização'},{'icone':'x','rotulo':'Não aprovado'}], iw=330,
                                      em=rel(t0, t0+.2, W('estourar', 164), W('pedir a monetizacao', 167), W('nao ser aprovado', 168)),
                                      fx=[{'tipo':'views','t':r(W('estourar', 164), t0)+.3,'de':10000,'ate':900000,'x':960,'y':190,'dur':2.2}])
t0 = W('entao voce precisa', 169); cena(t0, 'palavra', texto='ATENÇÃO', sub='fique muito atento a isso')
t0 = W('entao se voce e novo', 172); cena(t0, 'icones', titulo='Tome cuidado', itens=[{'icone':'usuario','rotulo':'Canal novo'},{'icone':'coroa','rotulo':'Canal monetizado'}], em=rel(t0, t0+.2, W('canal monetizado', 175)))
t0 = W('quando voce for criar', 182); cena(t0, 'compara', a={'icone':'copia','rotulo':'Copiar','texto':'roteiro, título e capa iguais','tag':'problema'}, b={'icone':'alvo','rotulo':'Modelar','texto':'mesmo tema, do seu jeito','tag':'o método'}, meio='≠', meioSub='não confunda')
t0 = W('modelagem e a gente', 188); cena(t0, 'palavra', texto='MODELAR', sub='é pegar o estilo do tema')

# ---------------- NA PRÁTICA: GRAVAÇÃO DO USUÁRIO (192–330 s) ----------------
t0 = W('eu vou dar um exemplo', 191); cena(t0, 'titulo', rotulo='Exemplo', titulo='Na prática', sub='dentro do YouTube')
t0 = W('pesquisei', 194); cena(t0, 'gravacao', **GRAV, etiqueta='PESQUISA NO YOUTUBE',
     foco=[{'t':.15,'x':820,'y':40,'s':2.2,'d':.8}],
     marcas=[{'t':.7,'x':505,'y':10,'w':640,'h':50,'rotulo':'o tema do vídeo','lado':'baixo'}])
t0 = W('canal de game', 197); cena(t0, 'logo', icone='controle', nome='Canal de game', sub='só um exemplo')
t0 = W('serve para qualquer', 199); cena(t0, 'icones', titulo='Serve para qualquer nicho', itens=[{'icone':'controle','rotulo':'Game'},{'icone':'bola','rotulo':'Futebol'},{'icone':'cerebro','rotulo':'Curiosidade'},{'icone':'mic','rotulo':'Podcast'}],
                                        em=rel(t0, t0+.2, t0+.6, t0+1.0, t0+1.4), tam=210)
t0 = W('eu so estou dando', 202); cena(t0, 'palavra', texto='EXEMPLO', sub='nem tenho canal de game')
t0 = W('dei fuga em', 207); cena(t0, 'gravacao', **GRAV, etiqueta='VÍDEO QUE DEU CERTO',
     foco=[{'t':.5,'x':800,'y':470,'s':1.55,'d':.9}, {'t':r(W('453', 211), t0)-.3,'x':900,'y':420,'s':1.9,'d':.7}],
     marcas=[{'t':r(W('estrelas', 209), t0),'ate':r(W('453', 211), t0)-.3,'x':846,'y':345,'w':420,'h':58,'rotulo':'o título','lado':'cima'},
             {'t':r(W('453', 211), t0),'x':842,'y':404,'w':132,'h':30,'rotulo':'453 mil views','lado':'baixo'}],
     fx=[{'tipo':'views','t':r(W('453', 211), t0)+.2,'de':0,'ate':453000,'x':960,'y':120,'dur':2.4}])
t0 = W('voce pode ver que tem', 215); cena(t0, 'gravacao', **GRAV, ent='corte', etiqueta='OUTRO CANAL, MESMO TEMA',
     foco=[{'t':.3,'x':800,'y':560,'s':1.3,'d':.8}, {'t':r(W('dei fuga na base', 223), t0)-.2,'x':820,'y':700,'s':1.75,'d':.8}],
     marcas=[{'t':r(W('flash', 220), t0),'ate':r(W('lipao', 222), t0),'x':846,'y':332,'w':310,'h':30,'rotulo':'um canal','lado':'baixo'},
             {'t':r(W('lipao', 222), t0),'ate':r(W('dei fuga na base', 223), t0),'x':846,'y':709,'w':300,'h':32,'rotulo':'outro canal','lado':'baixo'},
             {'t':r(W('dei fuga na base', 223), t0)+.4,'x':846,'y':595,'w':400,'h':66,'rotulo':'mesmo tema','lado':'cima'}])
t0 = W('voces podem ver', 229); cena(t0, 'compara', a={'img':IMG['a'],'rotulo':'Dei Fuga em 6 Estrelas...','tag':'453 mil'}, b={'img':IMG['b'],'rotulo':'GTA 6 - Dei FUGA na BASE MILITAR','tag':'1,1 mi'}, cw=700, ch=394, y=300, gap=200, meio='≈', meioSub='mesmo tema')
t0 = W('a capinha', 236); cena(t0, 'compara', a={'img':IMG['a'],'rotulo':'Capa 1'}, b={'img':IMG['b'],'rotulo':'Capa 2','tag':'outro ângulo'}, cw=700, ch=394, y=300, gap=200, meio='≈', meioSub='capa parecida')
t0 = W('e isso que voces', 243); cena(t0, 'palavra', texto='É ISSO', sub='que você precisa fazer')
t0 = W('e o video dele', 245); cena(t0, 'icones', titulo='Cada um tem o seu', itens=[{'icone':'roteiro','rotulo':'A história dele'},{'icone':'roteiro','rotulo':'O roteiro do outro canal'}],
                                    em=rel(t0, t0+.2, W('esse outro canal', 250)))
t0 = W('nada e copiado', 252); cena(t0, 'icones', itens=[{'icone':'copia','rotulo':'Copiado','selo':'x'},{'icone':'engrenagem','rotulo':'Construído novo','selo':'ok'}], em=rel(t0, t0+.2, W('construido', 254)))
t0 = W('porque o que chama', 255); cena(t0, 'icones', titulo='O que faz a pessoa clicar', itens=[{'icone':'titulo','rotulo':'Título'},{'icone':'imagem','rotulo':'Capinha'}],
                                      em=rel(t0, t0+.3, W('capinha', 261)))
t0 = W('ele viu que', 262); cena(t0, 'fluxo', itens=[{'icone':'foguete','rotulo':'Vídeo deu certo'},{'icone':'alvo','rotulo':'Modelou'},{'icone':'play','rotulo':'Vídeo novo'}], em=rel(t0, t0+.2, W('modelou', 264), W('modelou', 264)+.7))
t0 = W('esse video aqui o de baixo', 265); cena(t0, 'gravacao', **GRAV, etiqueta='QUEM MODELOU QUEM?',
     foco=[{'t':.3,'x':800,'y':720,'s':1.6,'d':.8}, {'t':r(W('esse outro aqui', 271), t0),'x':800,'y':330,'s':1.6,'d':.8}, {'t':r(W('mas esta quase', 273), t0),'x':820,'y':480,'s':1.2,'d':.8}],
     marcas=[{'t':r(W('um milhao', 270), t0),'ate':r(W('esse outro aqui', 271), t0),'x':842,'y':661,'w':126,'h':30,'rotulo':'bateu 1 milhão','lado':'baixo'},
             {'t':r(W('esse outro aqui', 271), t0)+.4,'ate':r(W('mas esta quase', 273), t0),'x':846,'y':215,'w':420,'h':64,'rotulo':'modelou','lado':'baixo'},
             {'t':r(W('mesmo tempo', 274), t0),'x':904,'y':283,'w':74,'h':22},
             {'t':r(W('mesmo tempo', 274), t0)+.1,'x':898,'y':661,'w':70,'h':22,'rotulo':'mesma época','lado':'baixo'}],
     fx=[{'tipo':'views','t':r(W('um milhao', 270), t0)+.1,'de':0,'ate':1100000,'fmt':'mi','x':960,'y':120,'dur':2.2}])
t0 = W('enfim', 277); cena(t0, 'gravacao', **GRAV, ent='corte', etiqueta='OUTRO ESTILO, MESMO PADRÃO',
     foco=[{'t':.2,'x':960,'y':560,'s':1.05,'d':.7}, {'t':r(W('fugir da policia', 284), t0),'x':800,'y':440,'s':1.6,'d':.8}],
     marcas=[{'t':r(W('estilo do titulo', 288), t0),'ate':r(W('capinha dele', 290), t0),'x':846,'y':298,'w':420,'h':64,'rotulo':'estilo do título','lado':'baixo'},
             {'t':r(W('capinha dele', 290), t0)+.2,'x':331,'y':295,'w':495,'h':281,'rotulo':'capa mais diferente','lado':'baixo'}])
t0 = W('o youtube ele e isso', 292); cena(t0, 'logo', icone='youtube', nome='O YouTube é isso')
tq = W('olha so a capinha', 307)
t0 = W('aqui tem um outro', 296); cena(t0, 'gravacao', **GRAV, etiqueta='O PADRÃO DA CAPA',
     foco=[{'t':.5,'x':820,'y':500,'s':1.35,'d':.9}, {'t':r(tq, t0),'x':578,'y':512,'s':2.15,'d':.9}],
     marcas=[{'t':r(W('outro canal', 300), t0),'ate':r(W('tres semanas', 302), t0),'x':846,'y':487,'w':320,'h':30,'rotulo':'outro canal','lado':'baixo'},
             {'t':r(W('tres semanas', 302), t0)+.3,'ate':r(W('dando fuga', 305), t0),'x':842,'y':439,'w':136,'h':24,'rotulo':'253 mil views','lado':'baixo'},
             {'t':r(W('dando fuga', 305), t0),'ate':r(tq, t0),'x':846,'y':374,'w':430,'h':66,'rotulo':'mesmo tema','lado':'cima'},
             {'t':r(W('estrelinha', 314), t0),'ate':r(W('cenario', 315), t0),'x':672,'y':376,'w':152,'h':28,'rotulo':'estrelinhas','lado':'cima'},
             {'t':r(W('cenario', 315), t0),'ate':r(W('fotinha', 318), t0),'x':430,'y':400,'w':390,'h':175,'rotulo':'cenário do jogo','lado':'baixo'},
             {'t':r(W('fotinha', 318), t0),'x':333,'y':378,'w':88,'h':108,'rotulo':'foto dele jogando','lado':'dir'}],
     fx=[{'tipo':'views','t':r(W('tres semanas', 302), t0)+.5,'de':0,'ate':253000,'x':960,'y':120,'dur':2.2}])
t0 = W('sempre existe', 321); cena(t0, 'palavra', texto='OUTRO LADO', sub='sempre existe um jeito novo de fazer')
t0 = W('voces so vao pegar', 325); cena(t0, 'fluxo', itens=[{'icone':'alvo','rotulo':'Pegue o tema'},{'icone':'raio','rotulo':'Faça do seu jeito'}], em=rel(t0, t0+.2, W('da forma', 328)))

# ---------------- REGRA: DIRETRIZES DA COMUNIDADE (330–390 s) ----------------
t0 = W('uma coisa que e muito', 330); cena(t0, 'titulo', ent='feixe', rotulo='Regra 01', titulo='Diretrizes da Comunidade', sub='valem para qualquer vídeo, monetizado ou não')
t0 = W('entao um exemplo', 339); cena(t0, 'icones', titulo='Não pode', itens=[{'icone':'x','rotulo':'Violência explícita'},{'icone':'chat','rotulo':'Ódio e assédio'},{'icone':'cadeado','rotulo':'Golpes e spam'}],
                                     em=rel(t0, W('violencia', 341), W('discurso', 342), W('golpes', 345)))
t0 = W('entao tipo vamos', 347); cena(t0, 'palavra', texto='GOLPE?', sub='e se o vídeo fala disso')
t0 = W('tudo depende', 351); cena(t0, 'icones', titulo='Depende da forma que você fala', itens=[{'icone':'chat','rotulo':'Explicar o caso','selo':'ok'},{'icone':'alvo','rotulo':'Incentivar','selo':'x','emSelo':r(W('pode ter certeza', 358), t0)}],
                                  em=rel(t0, t0+.2, W('incentivando', 356)))
t0 = W('tambem conteudos perigosos', 361); cena(t0, 'icones', titulo='Também não pode', tam=200, itens=[{'icone':'raio','rotulo':'Conteúdo perigoso'},{'icone':'usuario','rotulo':'Criança em risco'},{'icone':'chat','rotulo':'Desinformação','sub':'saúde e eleições'},{'icone':'copia','rotulo':'Se passar por outro'}],
                                                em=rel(t0, t0+.3, W('crianca', 363), W('desinformacoes', 366), W('se passar', 371)))
t0 = W('voce nao copia', 374); cena(t0, 'palavra', texto='NÃO COPIE', sub='outro canal')
t0 = W('porque creneu', 376); cena(t0, 'viewsgrana', video='videos-usuario/disruptivo/surfe-onda.mp4', titulo='O que aconteceu com a marca de surfe?', de=20000, ate=850000, rpm=1.2, fxEm=[],
                                    carimbo={'t':r(W('trabalho serio', 381), t0)+.2,'txt':'trabalho sério'}, fx=[{'tipo':'dinheiro','t':1.4,'x':1480,'y':430,'n':7}])
t0 = W('e pra gente', 383); cena(t0, 'palavra', texto='TRABALHO', sub='não é só postar e esperar dinheiro')

# ---------------- POLÍTICAS, CONTEÚDO REUTILIZADO, STRIKES (390–450 s) ----------------
t0 = W('sempre o youtube', 389); cena(t0, 'calendario', mes='Janeiro', ano=2027, inicio=5, dias=31, marcas=[{'dia':12,'t':r(W('atualiza', 391), t0),'rotulo':'regras atualizadas','circulo':True}])
t0 = W('entao se voces vao', 393); cena(t0, 'logo', icone='livro', nome='Políticas do YouTube', sub='fique sempre atento')
t0 = W('eu vou deixar um link', 400); cena(t0, 'ytvideo', video='videos-usuario/disruptivo/praia-guarda-sois.mp4', titulo='As regras do YouTube que derrubam canais', canal='Seu canal', inscritos='98 mil inscritos', views=.42, quando='há 2 dias',
     desc=['Nesta aula: diretrizes, conteúdo reutilizado e strikes.','Capítulos: 0:00 início • 3:12 modelar × copiar • 5:30 regras','','📄 Políticas do YouTube: link aqui','📸 Instagram: @seucanal'], destaque=3, emRolar=1.0,
     sugeridos=[VK[0],VK[1],VK[2]])
t0 = W('aqui eu to explicando', 407); cena(t0, 'icones', titulo='Para não ter problema', itens=[{'icone':'dinheiro','rotulo':'Perder a monetização','selo':'x'},{'icone':'copia','rotulo':'Copiar','selo':'x'}], em=rel(t0, t0+.2, W('ou copiar', 414)))
t0 = W('porque o youtube entende', 415); cena(t0, 'titulo', rotulo='Regra 02', titulo='Conteúdo reutilizado', sub='copiar e só jogar no seu canal')
t0 = W('porque tambem existe', 424); cena(t0, 'titulo', ent='feixe', rotulo='Regra 03', titulo='Strikes', sub='três strikes e você perde o canal')
t0 = W('tudo isso e relacionado', 430); cena(t0, 'icones', titulo='O strike vem do que você posta', itens=[{'icone':'filme','rotulo':'O que você posta'},{'icone':'x','rotulo':'Violência, golpe...'}], setas=True, em=rel(t0, t0+.2, W('tanto em violencia', 433)))
t0 = W('entao se voce levou', 438); cena(t0, 'numero', icone='x', rotulo='Strikes', de=0, ate=3, dur=.8, acima='levou', abaixo='perde o canal')
t0 = W('e quando voce leva', 441); cena(t0, 'palavra', texto='MARCADO', sub='já no primeiro strike o algoritmo segura o canal')

# ---------------- NÃO COMPRE INSCRITOS (450–485 s) ----------------
t0 = W('entao um outro ponto', 450); cena(t0, 'palavra', ent='feixe', texto='ALGORITMO', sub='mais um ponto para não estragar')
t0 = W('do canal de voces', 457); cena(t0, 'icones', itens=[{'icone':'dinheiro','rotulo':'Comprar inscritos','selo':'x','emSelo':r(W('nao comprem', 458), t0)+.3},{'icone':'grafico','rotulo':'Estraga o algoritmo'}], setas=True, em=rel(t0, t0+.2, W('estragar o algoritmo', 461)))
t0 = W('entao o youtube ele ve', 463); cena(t0, 'compara', a={'icone':'x','rotulo':'Inscrito comprado','texto':'não assiste, não interage'}, b={'icone':'ok','rotulo':'Inscrito de verdade','texto':'gostou do vídeo e se inscreveu'}, meio='vs')
t0 = W('entao galera e isso', 476); cena(t0, 'logo', icone='livro', nome='Leia as políticas do YouTube', sub='isso é muito importante')
fim = PAL[-1]['e']
cena(round(fim + .2, 2), 'titulo', ent='feixe', rotulo='Até a', titulo='Próxima aula')

C.sort(key=lambda c: c['t'])
for a, b in zip(C, C[1:]):
    if b['t'] - a['t'] < 1.5: print('AVISO cena curta', a['t'], a['tipo'], '→', b['t'], b['tipo'])
for c in C:
    if isinstance(c.get('em'), list): c['em'] = [max(0, x) for x in c['em']]
dur = round(fim + 3.5, 2)
R = {'base': '../', 'cfg': {'trK':1.4}, 'audio': '../videos/aula-modelar-videos/audio/narracao.mp3', 'duracao': dur, 'cenas': C,
     'som': {'trilhas': [{'t':0,'nome':'abertura','db':-15},{'t':W('ao final dessa aula', 36),'nome':'aula','db':-30,'xf':3.0},{'t':round(fim+.2,2),'nome':'abertura','db':-12,'xf':1.2}],
             'cortes': [{'t':W('nada e copiado', 252),'dur':.7},{'t':W('uma coisa que e muito', 330),'dur':.8}],
             'sfx': [{'t':round(W('seu canal', 4)+.35,2),'nome':'ding','db':-20}]}}
open(os.path.join(AQUI, '..', 'roteiro.js'), 'w').write('// Gerado por build/roteiro.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
ds = [b['t'] - a['t'] for a, b in zip(C, C[1:])]
print(f'{len(C)} cenas em {dur:.0f} s; média {sum(ds)/len(ds):.1f} s; maiores:', sorted([(round(d,1), C[i]['t'], C[i]['tipo']) for i, d in enumerate(ds)], reverse=True)[:8])
from collections import Counter; print('entradas:', Counter(c['ent'] for c in C))
