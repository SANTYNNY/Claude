"""Gera videos/aula-ia-ferramentas/roteiro.js (edição grid1) a partir de palavras.json (meu_áudio3.mp3).
Aula: as 3 ferramentas do método (ElevenLabs, Claude, Gemini), planos, créditos e custo × equipe antiga.
Telas novas: L31 vozia (ElevenLabs) e L32 geminiapp (Gemini). A tela real do ElevenLabs (print do usuário) entra como gravacao de 1 quadro."""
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

PJ = '../videos/aula-ia-ferramentas/'
CAP = json.load(open(os.path.join(AQUI, '..', '..', '..', 'cerebro-aula', 'capas', 'capas.json')))
CP = {os.path.basename(c['arquivo'])[:-4]: c['arquivo'] for k, v in CAP.items() if isinstance(v, list) for c in v}
EL, CL, GM, AN = 'logo:logos/elevenlabs.png', 'claude', 'logo:logos/gemini.png', 'logo:logos/anthropic.png'
VG = [{'titulo':'Orkut: o renascimento?','canal':'Canal Grande','views':2.4,'quando':'há 1 semana','img':CP['orkut-renascimento']},
      {'titulo':'A crise bilionária do banco','canal':'Canal Grande','views':1.9,'quando':'há 2 semanas','img':CP['crise-bilionaria-banco']},
      {'titulo':'Desabou: a queda da marca','canal':'Canal Grande','views':3.1,'quando':'há 3 semanas','img':CP['desabou-puma']},
      {'titulo':'O pior filme da Marvel','canal':'Canal Grande','views':1.2,'quando':'há 1 mês','img':CP['pior-filme-marvel']}]
VOZES = [{'nome':'Rafael','tipo':'Narrador · grave'},{'nome':'Bia','tipo':'Calma · conversa'},{'nome':'Léo','tipo':'Documentário'},
         {'nome':'Duda','tipo':'Animada · jovem'},{'nome':'Marcos','tipo':'Suspense'},{'nome':'Clara','tipo':'Aula · clara'}]
ELEVEN = dict(grav=PJ + 'imgs/eleven', fps=30, n=1, ofs=0, rw=2000, rh=1083, url='elevenlabs.io/app/home')
C = []
N = [0]
TELA = {'ytcanal','vozia','geminiapp','claudeapp','gravacao','calendario','viewsgrana','capaeditor','caderno','mesa3d'}
def cena(t, tipo, ent=None, **k):
    """grid1: entradas subir/feixe (zoom quase não aparece no fundo azul e o comparador mede a transição curta)"""
    N[0] += 1
    if ent is None: ent = 'subir' if N[0] % 2 else 'feixe'
    k['t'] = t; k['tipo'] = tipo; k['ent'] = ent; C.append(k); return t
def rel(t0, *ts): return [round(t - t0, 2) for t in ts]
def r(t, t0): return round(t - t0, 2)

# ---------------- GANCHO (0–36 s) ----------------
cena(0, 'ytcanal', ent='corte', canal='Canal Grande', handle='canalgrande', inscritos='2,4 mi de inscritos', nvideos='620 vídeos', paleta=1, logo=2, itens=VG, viral={'i':2,'t':1.6,'de':.4,'ate':3.1,'dur':1.8})
t0 = W('precisa de pesquisador', 5); cena(t0, 'icones', titulo='Quem trabalha num canal grande', tam=210, itens=[{'icone':'lupa','rotulo':'Pesquisador'},{'icone':'roteiro','rotulo':'Roteirista'},{'icone':'mic','rotulo':'Narrador'},{'icone':'filme','rotulo':'Editor'}],
                                          em=rel(t0, W('pesquisador', 6), W('roteirista', 7), W('narrador', 8), W('editor', 9)))
t0 = W('design de capa', 10); cena(t0, 'icones', titulo='E ainda', itens=[{'icone':'imagem','rotulo':'Designer de capa'},{'icone':'tendencia','rotulo':'Cuidar do SEO'}], em=rel(t0, t0+.3, W('seo', 12)))
t0 = W('as vezes sao', 13); cena(t0, 'numero', icone='equipe', rotulo='Equipe', de=0, ate=7, dur=1.4, acima='às vezes são', abaixo='pessoas recebendo salário',
                                 fx=[{'tipo':'dinheiro','t':r(W('salario', 16), t0),'x':1310,'y':560,'n':8}])
t0 = W('e agora atualmente', 17); cena(t0, 'icones', titulo='A sua equipe agora', tam=230, itens=[{'icone':EL,'rotulo':'ElevenLabs'},{'icone':CL,'rotulo':'Claude'},{'icone':GM,'rotulo':'Gemini'}],
                                      em=rel(t0, W('olha so', 19), W('tres ferramentas', 21), W('ferramentas', 21)+.5))
t0 = W('e uma delas', 22.5); cena(t0, 'logo', icone=CL, nome='Faz quase tudo sozinha', sub='uma das três ferramentas')
t0 = W('e nessa aula', 25); cena(t0, 'titulo', ent='feixe', rotulo='Aula de ferramentas', titulo='As 3 ferramentas de IA', sub='ElevenLabs, Claude e Gemini')
t0 = W('te mostrar', 28.3); cena(t0, 'checklist', titulo='Nesta aula', itens=['Cada uma das 3 ferramentas','O que ela faz no nosso método','Tudo pronto pra começar a produzir'],
                                em=rel(t0, t0+.3, W('te mostrar', 28), W('no final', 31)))

# ---------------- FERRAMENTA 01: ELEVENLABS (36–125 s) ----------------
t0 = W('bom e uma das', 36); cena(t0, 'palavra', texto='OPCIONAL', sub='talvez você nem precise dessa ferramenta')
t0 = W('mas primeiro voce', 43); cena(t0, 'compara', a={'icone':'mic','rotulo':'Sua voz','texto':'você mesmo narra o vídeo'}, b={'icone':'onda','rotulo':'Voz com IA','texto':'a inteligência artificial narra'}, meio='ou', meioSub='narração do vídeo')
t0 = W('entao aqui eu vou', 52); cena(t0, 'titulo', rotulo='Ferramenta 01', titulo='ElevenLabs', sub='narração com inteligência artificial')
t0 = W('entao elevelebs', 54.5); cena(t0, 'vozia', modo='vozes', vozes=VOZES, url='elevenlabs.io/app/voice-library', em=[.4,.55,.7,.85,1.0,1.15], emPlay=r(W('tipos de vozes', 57), t0)+.2, play=1)
t0 = W('se voce usar o plano', 59); cena(t0, 'gravacao', **ELEVEN, etiqueta='PLANO GRATUITO',
     foco=[{'t':.35,'x':1600,'y':260,'s':1.45,'d':.9}, {'t':r(W('10 mil', 62), t0)-.3,'x':1860,'y':140,'s':2.4,'d':.8}],
     marcas=[{'t':r(W('10 mil', 62), t0)+.3,'x':1745,'y':118,'w':240,'h':62,'rotulo':'10 mil créditos grátis','lado':'baixo'}])
t0 = W('entao se voce gastar', 64); cena(t0, 'vozia', modo='tts', texto='Em 2004, uma rede social mudou a internet do Brasil...', emTexto=.2, cps=45, emGerar=1.1, voz=2,
                                         creditos={'de':1200,'ate':0,'em':r(W('todos os creditos', 65), t0),'dur':.9})
t0 = W('as vezes da pra', 66.5); cena(t0, 'icones', titulo='Acabaram os créditos?', setas=True, itens=[{'icone':'usuario','rotulo':'Outra conta'},{'icone':'email','rotulo':'Outro e-mail'}], em=rel(t0, W('outra conta', 68), W('outro e', 68.5)))
t0 = W('porque todo mes', 71); cena(t0, 'calendario', mes='Fevereiro', ano=2027, inicio=1, dias=28, marcas=[{'dia':1,'t':r(W('volta aos', 73), t0),'rotulo':'10 mil créditos de novo','circulo':True}])
t0 = W('o que nao da', 77); cena(t0, 'icones', titulo='No plano gratuito', itens=[{'icone':'onda','rotulo':'Vozes prontas','selo':'ok'},{'icone':'mic','rotulo':'Clonar voz','selo':'x','emSelo':r(W('clonando', 79.5), t0)}], em=rel(t0, t0+.3, W('clonando', 79.5)-.3))
t0 = W('entao vamos supor', 80.5); cena(t0, 'palavra', texto='CLONAR', sub='a voz de um personagem...')
t0 = W('ou usar a sua', 86.5); cena(t0, 'fluxo', itens=[{'icone':'mic','rotulo':'A sua voz'},{'icone':EL,'rotulo':'ElevenLabs'},{'icone':'onda','rotulo':'Voz clonada'}], iw=380, em=rel(t0, t0+.2, W('clonar a sua', 88.5), W('gerar ali', 90)))
t0 = W('as vezes voce nao tem', 91); cena(t0, 'icones', titulo='Sem precisar gravar', itens=[{'icone':'mic','rotulo':'Sem microfone','selo':'x'},{'icone':'relogio','rotulo':'Sem gravar cada vídeo','selo':'x'}],
                                          em=rel(t0, t0+.3, W('nao quer gravar', 93)))
t0 = W('voce so faz', 95.5); cena(t0, 'vozia', modo='clonar', url='elevenlabs.io/app/voice-lab', emGravar=r(W('grava a sua', 97), t0), durGravar=2.3, emPronto=r(W('clona', 100.5), t0), nomeVoz='Minha voz')
t0 = W('ai voce so joga', 101.5); cena(t0, 'vozia', modo='tts', texto='Você sabe quantas pessoas trabalham num canal grande?', emTexto=.25, cps=40,
                                        emGerar=r(W('gera tudo', 103), t0), voz=0, vozes=['Minha voz · clonada','Rafael · Narrador','Bia · Calma','Léo · Documentário'],
                                        creditos={'de':10000,'ate':9420,'em':r(W('gera tudo', 103), t0)+.3,'dur':.8})
t0 = W('entao se voce vai criar', 104.5); cena(t0, 'mesa3d', video='videos-usuario/canetando/reporter-estadio.mp4', titulo='Bastidores do clássico', canal='Seu canal', inscritos='12 mil inscritos', rotulo='o seu canal, com a sua voz')
t0 = W('mas voce que vai', 109.5); cena(t0, 'icones', titulo='Vai narrar com a sua voz?', setas=True, itens=[{'icone':'mic','rotulo':'Você narra o roteiro'},{'icone':EL,'rotulo':'ElevenLabs','sub':'nem precisa','selo':'x','emSelo':r(W('nao precisa nem', 113), t0)}],
                                            em=rel(t0, t0+.3, W('nao precisa nem', 113)-.4))
t0 = W('agora se voce vai', 116); cena(t0, 'icones', titulo='Narração com IA?', setas=True, itens=[{'icone':'onda','rotulo':'Voz com IA'},{'icone':EL,'rotulo':'ElevenLabs','sub':'aí precisa','selo':'ok','emSelo':r(W('precisar usar', 121), t0)}],
                                    em=rel(t0, t0+.3, W('precisar usar', 121)-.3))

# ---------------- FERRAMENTA 02: CLAUDE (125–208 s) ----------------
t0 = W('entao esse e o primeiro', 123.8); cena(t0, 'palavra', texto='PONTO 1', sub='ElevenLabs só se a narração for com IA')
t0 = W('e o principal', 125); cena(t0, 'titulo', rotulo='Ferramenta 02', titulo='Claude', sub='o cérebro da nossa estrutura')
t0 = W('entao voces vao ver', 130.5); cena(t0, 'logo', icone=CL, nome='Claude', sub='uma inteligência artificial')
t0 = W('criado pela', 134); cena(t0, 'logo', icone=AN, nome='Anthropic', sub='a empresa que criou o Claude')
t0 = W('mas voce conversa', 137.5); cena(t0, 'claudeapp', pedido='Me ajuda a escrever o roteiro de um vídeo sobre a volta do Orkut', emPedido=.3, cps=48,
                                         passos=['Pesquisando o tema','Escrevendo o roteiro'], saida={'tipo':'texto','linhas':['<b>Roteiro: A volta do Orkut</b>','Gancho: “Lembra da rede social que parou o Brasil?”','Parte 1: como o Orkut nasceu em 2004…']})
t0 = W('entao ele tambem funciona', 144); cena(t0, 'icones', titulo='Funciona em tudo', itens=[{'icone':'computador','rotulo':'Computador'},{'icone':'celular','rotulo':'Android'},{'icone':'celular','rotulo':'iPhone'}],
                                               em=rel(t0, W('computador', 146), W('android', 147.5), W('iphone', 148)))
t0 = W('entao voce so mandar', 149.3); cena(t0, 'chat', texto='Encontra 5 vídeos virais de curiosidade dessa semana e me explica por que deram certo')
t0 = W('claro tambem', 155); cena(t0, 'caderno', titulo='Pra ele fazer certo', itens=['Saber conversar com ele','Mandar a estrutura certa','Os prompts certos'],
                                em=rel(t0, t0+.3, W('mandar as estruturas', 158), W('os prontes', 159.5)), marca='check')
t0 = W('e o cloud ele tem um plano', 161.3); cena(t0, 'ladoalado', titulo='Planos do Claude', a={'icone':CL,'rotulo':'Plano gratuito','valor':'R$ 0','sub':'quase nada dá pra fazer'}, b={'icone':CL,'rotulo':'Plano menor','valor':'R$ 110','cor':'verde','sub':'já dá pra fazer tudo'}, em=rel(t0, t0+.2, W('nao vai conseguir', 165)+.3))
t0 = W('o cloud ele tem varios', 167.5); cena(t0, 'icones', titulo='Planos do Claude', tam=220, itens=[{'icone':'presente','rotulo':'Gratuito'},{'icone':CL,'rotulo':'Plano menor','sub':'R$ 110 por mês'},{'icone':'foguete','rotulo':'Planos maiores','sub':'mais crédito'}],
                                               em=rel(t0, t0+.3, W('de 110', 171.8), W('planos um pouco', 172.9)))
t0 = W('maiores que sao', 176); cena(t0, 'icones', titulo='Planos maiores', itens=[{'icone':'foguete','rotulo':'Quem usa mais o app'},{'icone':'raio','rotulo':'Precisa de mais crédito'}], em=rel(t0, t0+.3, W('precisa de mais', 180)))
t0 = W('so que eu uso', 181.8); cena(t0, 'numero', icone=CL, rotulo='Plano menor', pre='R$ ', de=0, ate=110, dur=1.0, acima='o plano que eu uso', abaixo='por mês: já dá pra tudo', cor='#22c55e')
t0 = W('entao se voce comecar', 189.5); cena(t0, 'fluxo', itens=[{'icone':CL,'rotulo':'Comece no menor'},{'icone':'grafico','rotulo':'Muito conteúdo'},{'icone':'foguete','rotulo':'Sobe de plano'}],
                                            em=rel(t0, t0+.3, W('demanda muito', 191.5), W('subindo', 194)))
t0 = W('entao galera como', 196); cena(t0, 'icones', titulo='O Claude faz de tudo', tam=200, itens=[{'icone':'roteiro','rotulo':'Roteiro'},{'icone':'tendencia','rotulo':'Pesquisa de virais'},{'icone':'filme','rotulo':'Edição'},{'icone':'imagem','rotulo':'Capas'}],
                                       em=rel(t0, t0+.3, W('pesquisa', 202), W('edicao', 204.5), W('capas', 205.5)))

# ---------------- FERRAMENTA 03: GEMINI (208–257 s) ----------------
t0 = W('mas a gente vai usar', 207.8); cena(t0, 'titulo', rotulo='Ferramenta 03', titulo='Gemini', sub='edição da capa')
t0 = W('e o outro aplicativo', 212.4); cena(t0, 'geminiapp', pedido='Crie uma capa de YouTube realista: o Orkut voltando, logo antiga e cara de surpresa', emPedido=.3, cps=46, cursor=True,
                                            imgs=[CP['orkut-renascimento']], emImagem=r(W('miniaturas', 217), t0))
t0 = W('voce pode usar o plano', 218.5); cena(t0, 'icones', titulo='Plano gratuito do Gemini', itens=[{'icone':GM,'rotulo':'Pode usar','selo':'ok'},{'icone':'relogio','rotulo':'Tem um limite'}],
                                              em=rel(t0, t0+.3, W('certo limite', 223)))
t0 = W('se voce gera um tanto', 223.6); cena(t0, 'cartoes', imgs=[CP['ganhe-dinheiro-capcut'],CP['novela-de-ia-escola-famosos'],CP['full-workflow-edicao'],CP['acabou-jornal-extra']], modo='linha', cw=420, ch=236,
                                              fx=[{'tipo':'views','t':r(W('acabe seu credito', 227.5), t0),'de':40,'ate':0,'suf':' imagens restantes','x':960,'y':760,'dur':1.8}])
t0 = W('mas qualquer coisa', 228.8); cena(t0, 'icones', titulo='Acabou o limite?', setas=True, itens=[{'icone':'usuario','rotulo':'Outra conta'},{'icone':'email','rotulo':'Outro e-mail'}], em=rel(t0, W('outra conta', 230.5), W('outro e', 231.5)))
t0 = W('a gente vai ter aula', 235.3); cena(t0, 'palavra', texto='AULA DE CAPA', sub='vamos ver passo a passo como criar')
t0 = W('mas o cloud tambem', 238.4); cena(t0, 'capaeditor', agente='Claude montando a capa…',
     camadas=[{'tipo':'fundo','estilo':'noite','nome':'Fundo'},{'tipo':'img','img':PJ+'imgs/surfe.jpg','x':40,'y':60,'w':560,'h':490,'nome':'Imagem'},{'tipo':'texto','txt':'A MARCA<br>ACABOU?','x':630,'y':180,'w':440,'tam':88,'nome':'Título'},{'tipo':'seta','x':500,'y':330,'w':160,'nome':'Seta'},{'tipo':'textura','nome':'Textura'}],
     em=rel(t0, t0+.5, W('cria a capa', 240), W('cria a capa', 240)+.9, W('quiserem usar', 243), W('capa de voces', 246.5)))
t0 = W('e o cloud fazer', 247); cena(t0, 'logo', icone=CL, nome='No estilo que você gosta', sub='pode usar o Claude pra capa também')
t0 = W('mas o gemini cria', 251.5); cena(t0, 'compara', a={'img':CP['desabou-puma'],'rotulo':'Claude','tag':'no seu estilo'}, b={'img':CP['crise-bilionaria-banco'],'rotulo':'Gemini','tag':'mais realista'}, cw=700, ch=394, y=300, gap=200, meio='vs', meioSub='tom e textura')

# ---------------- OS 3 APPS E O CUSTO (257–333 s) ----------------
t0 = W('entao galera e basicamente', 257.5); cena(t0, 'icones', titulo='Os 3 aplicativos do método', tam=230, itens=[{'icone':EL,'rotulo':'ElevenLabs','sub':'narração'},{'icone':CL,'rotulo':'Claude','sub':'o cérebro'},{'icone':GM,'rotulo':'Gemini','sub':'as capas'}],
                                                  em=rel(t0, t0+.3, t0+.7, t0+1.1))
t0 = W('ao decorrer', 261.5); cena(t0, 'caderno', titulo='Ao longo do curso', itens=['Novas ferramentas, se precisar','Outros módulos','Mais aulas'],
                                  em=rel(t0, t0+.3, W('outros modulos', 266.5), W('acrescentar', 267.5)))
t0 = W('a gente vai explicar', 269.3); cena(t0, 'palavra', texto='AULA PRÓPRIA', sub='cada aplicativo novo tem a sua aula')
t0 = W('mas em tese', 273.6); cena(t0, 'numero', icone='engrenagem', rotulo='A estrutura', de=0, ate=3, dur=.7, acima='em tese, são só', abaixo='aplicativos')
t0 = W('entao voces viram', 279); cena(t0, 'icones', titulo='Antes', itens=[{'icone':'equipe','rotulo':'Vários funcionários'},{'icone':'roteiro','rotulo':'Roteiro'},{'icone':'mic','rotulo':'Voz'},{'icone':'filme','rotulo':'Edição'}], tam=200,
     em=rel(t0, W('antes voce', 280.5), W('funcionarios', 282.5), W('roteiro e tal', 284), W('roteiro e tal', 284)+.4))
t0 = W('hoje em dia', 285.8); cena(t0, 'compara', a={'icone':'equipe','rotulo':'Antes','texto':'vários funcionários: roteiro, voz, edição','tag':'caro'}, b={'icone':CL,'rotulo':'Hoje','texto':'a IA faz tudo bonitinho','tag':'barato'}, meio='→', meioSub='a diferença')
t0 = W('voce nao vai gastar', 288.5); cena(t0, 'numero', icone='dinheiro', rotulo='Custo', pre='R$ ', de=0, ate=110, dur=1.6, acima='a estrutura toda', abaixo='por mês', cor='#22c55e')
t0 = W('nem que voce faca', 296.4); cena(t0, 'ladoalado', titulo='Já se paga', a={'icone':CL,'rotulo':'Você gasta nos apps','valor':'R$ 110','cor':'acc'}, b={'icone':'youtube','rotulo':'Você ganha no YouTube','valor':'R$ 500','cor':'verde'}, meio='vs', em=rel(t0, t0+.15, W('no youtube', 299.4)),
                                           fx=[{'tipo':'dinheiro','t':r(W('pagando o seu', 301), t0),'x':1400,'y':520,'n':8}])
t0 = W('e tem pessoas', 303.6); cena(t0, 'viewsgrana', video='videos-usuario/disruptivo/surfe-onda.mp4', titulo='O que aconteceu com a marca de surfe?', de=40000, ate=2600000, rpm=1.6, fxEm=[],
                                     fx=[{'tipo':'dinheiro','t':1.6,'x':1480,'y':430,'n':7}])
t0 = W('mas e possivel', 312.2); cena(t0, 'palavra', texto='É POSSÍVEL', sub='com trabalho e constância')
t0 = W('mas enfim galera', 314.5); cena(t0, 'ladoalado', a={'icone':'dinheiro','rotulo':'Você ganha','pre':'R$ ','de':0,'ate':3000,'cor':'verde','sub':'por mês'}, b={'icone':CL,'rotulo':'Paga nos apps','valor':'R$ 100','cor':'acc','sub':'por mês'}, meio='vs', em=rel(t0, t0+.3, W('pagando 100',318)-.3))
t0 = W('entao se fosse', 321.6); cena(t0, 'icones', titulo='Antigamente, por funcionário', tam=220, itens=[{'icone':'usuario','rotulo':'R$ 500'},{'icone':'usuario','rotulo':'R$ 800'},{'icone':'usuario','rotulo':'R$ 1.000'}],
                                     em=rel(t0, W('500', 324), W('800', 325.5), W('1000', 326)), fx=[{'tipo':'dinheiro','t':r(W('cada funcionario', 327), t0),'x':960,'y':520,'n':9}])
t0 = W('ai voce ficaria', 328.3); cena(t0, 'ladoalado', a={'icone':'equipe','rotulo':'Antes: equipe','valor':'R$ 5 mil','sub':'lucro muito baixo'}, b={'icone':CL,'rotulo':'Hoje: IA','valor':'R$ 110','cor':'verde','sub':'por mês'}, risca=True, em=[.1,.6])
t0 = W('beleza galera', 330.5); cena(t0, 'titulo', rotulo='Até a', titulo='Próxima aula', sub='as 3 ferramentas: ElevenLabs, Claude e Gemini')
fim = PAL[-1]['e']

C.sort(key=lambda c: c['t'])
for a, b in zip(C, C[1:]):
    if b['t'] - a['t'] < 1.5: print('AVISO cena curta', a['t'], a['tipo'], '→', b['t'], b['tipo'])
for c in C:
    if isinstance(c.get('em'), list): c['em'] = [max(0, x) for x in c['em']]
dur = round(fim + 3.0, 2)
R = {'base': '../', 'cfg': {'trK':1.4}, 'audio': '../videos/aula-ia-ferramentas/audio/narracao.mp3', 'duracao': dur, 'cenas': C,
     'som': {'trilhas': [{'t':0,'nome':'abertura','db':-15},{'t':W('e nessa aula', 25),'nome':'aula','db':-30,'xf':3.0},{'t':W('beleza galera', 330.5),'nome':'abertura','db':-13,'xf':1.0}],
             'cortes': [{'t':W('e o principal', 125),'dur':.6},{'t':W('mas a gente vai usar', 207.8),'dur':.6}],
             'sfx': [{'t':round(W('10 mil', 62)+.7,2),'nome':'ding','db':-20}]}}
open(os.path.join(AQUI, '..', 'roteiro.js'), 'w').write('// Gerado por build/roteiro.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
ds = [b['t'] - a['t'] for a, b in zip(C, C[1:])]
print(f'{len(C)} cenas em {dur:.0f} s; média {sum(ds)/len(ds):.1f} s; maiores:', sorted([(round(d,1), C[i]['t'], C[i]['tipo']) for i, d in enumerate(ds)], reverse=True)[:8])
