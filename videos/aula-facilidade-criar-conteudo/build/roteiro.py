"""Gera videos/aula-facilidade-criar-conteudo/roteiro.js (edição grid1) a partir de palavras.json.
Aula 01: a facilidade de criar conteúdo hoje com IA (antes: equipe, roteiro na mão, edição de um dia inteiro; hoje: o Claude faz).
Refeita em 24/12/2026 com as correções novas: paleta do curso, abertura, selo com o nome da aula, ilustração ao máximo,
vídeos 2D/3D/dinâmico do usuário (L35 estilos), caderno no roteiro, transcrição no YouTube (L33), arquivos arrastados (L34),
editor de vídeo, fotos e capas em 16:9 e sons de certo/errado nos selos."""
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

NOME = 'aula-facilidade-criar-conteudo'
PJ = f'../videos/{NOME}/'
CAP = json.load(open(os.path.join(AQUI, '..', '..', '..', 'cerebro-aula', 'capas', 'capas.json')))
CP = {os.path.basename(c['arquivo'])[:-4]: c['arquivo'] for k, v in CAP.items() if isinstance(v, list) for c in v}
FOTO = [PJ + f'imgs/fotos/foto{i}.jpg' for i in range(1, 10)]
EST = lambda n: f'videos-usuario/estilos/{n}.mp4'
DV = lambda n: f'videos-usuario/disruptivo/{n}.mp4'
CN = lambda n: f'videos-usuario/canetando/{n}.mp4'
CL, EL, PS = 'claude', 'logo:logos/elevenlabs.png', 'logo:logos/photoshop.png'
QD = lambda v, n: f'videos-usuario/_quadros/{v}/{n:03d}.jpg'

# vídeos de curiosidade (capas do usuário) e de futebol (capas do usuário)
VC = [{'titulo':'Orkut: o renascimento?','canal':'Mundo Curioso','views':2.4,'quando':'há 2 anos','img':CP['orkut-renascimento']},
      {'titulo':'A crise bilionária do banco','canal':'História Viva','views':1.1,'quando':'há 1 ano','img':CP['crise-bilionaria-banco']},
      {'titulo':'Desabou: a queda da marca','canal':'Documentários BR','views':.65,'quando':'há 3 anos','img':CP['desabou-puma']},
      {'titulo':'O fim do jornal Extra','canal':'Mundo Curioso','views':.9,'quando':'há 8 meses','img':CP['acabou-jornal-extra']},
      {'titulo':'O pior filme da Marvel','canal':'História Viva','views':.42,'quando':'há 1 ano','img':CP['pior-filme-marvel']},
      {'titulo':'Ganhe dinheiro com CapCut','canal':'Documentários BR','views':1.7,'quando':'há 2 anos','img':CP['ganhe-dinheiro-capcut']}]
VF = [{'titulo':'Quem é Yamal, o menino prodígio','canal':'Resenha FC','views':2.1,'quando':'há 3 semanas','img':CP['quem-e-yamal']},
      {'titulo':'A briga mais feia do ano','canal':'Futebol Raiz','views':1.0,'quando':'há 1 mês','img':CP['briga-feia']},
      {'titulo':'Bola de Ouro decidida por IA?','canal':'Bola na Rede','views':1.4,'quando':'há 3 semanas','img':CP['bola-de-ouro-ia']},
      {'titulo':'O fim do City?','canal':'Bola na Rede','views':.84,'quando':'há 2 semanas','img':CP['o-fim-do-city']},
      {'titulo':'Série B: Grêmio e Inter','canal':'Resenha FC','views':.31,'quando':'há 1 mês','img':CP['serie-b-gremio-inter']},
      {'titulo':'Por que tem esse nome?','canal':'Futebol Raiz','views':3.2,'quando':'há 2 meses','img':CP['por-que-tem-esse-nome']}]

C = []
N = [0]
def cena(t, tipo, ent=None, **k):
    """grid1: entradas subir/feixe alternadas (o comparador mede a transição curta)"""
    N[0] += 1
    if ent is None: ent = 'subir' if N[0] % 2 else 'feixe'
    k['t'] = t; k['tipo'] = tipo; k['ent'] = ent; C.append(k); return t
def rel(t0, *ts): return [round(t - t0, 2) for t in ts]
def r(t, t0): return round(t - t0, 2)

# ---------------- ABERTURA (0–16 s) ----------------
cena(0, 'titulo', ent='corte', rotulo='Aula 01', titulo='Criar conteúdo hoje', sub='a facilidade que a inteligência artificial trouxe')
t0 = W('facilidade'); cena(t0, 'mesa3d', video=CN('gol-rede'), titulo='O gol que ninguém esperava', canal='Seu canal', inscritos='12 mil inscritos', rotulo='criar conteúdo hoje')
t0 = W('inteligencia', 9); cena(t0, 'icones', titulo='A IA nas suas mãos', tam=220, itens=[{'icone':CL,'rotulo':'Claude'},{'icone':EL,'rotulo':'ElevenLabs'},{'icone':'logo:logos/gemini.png','rotulo':'Gemini'}], em=[.2,.45,.7])
t0 = W('mais rapido', 12); cena(t0, 'icones', itens=[{'icone':'raio','rotulo':'Mais rápido','selo':'ok'},{'icone':'dinheiro','rotulo':'Mais barato','selo':'ok'}], em=rel(t0, t0+.1, W('economizar', 13)))
# ---------------- HÁ 5 ANOS (16–52 s) ----------------
t0 = W('5', 16); cena(t0, 'calendario', mes='2020', ano='', inicio=3, dias=31, marcas=[{'dia':12,'t':.5,'rotulo':'há 5 anos atrás','circulo':True}])
t0 = W('youtube', 20); cena(t0, 'ytvideo', video=DV('fabrica'), titulo='A fábrica que mudou tudo — documentário', canal='Mundo Curioso', views=2.4, quando='há 5 anos')
t0 = W('3d', 23); cena(t0, 'estilos', titulo='Vídeo bem elaborado', itens=[{'video':EST('3d-a'),'rotulo':'3D'},{'video':EST('2d-a'),'rotulo':'2D'},{'video':EST('dinamico-a'),'rotulo':'Efeitos dinâmicos'}],
                      em=rel(t0, t0+.2, W('2d', 24), W('efeitos dinamicos', 25)))
t0 = W('dinheiro', 30); cena(t0, 'numero', icone='dinheiro', rotulo='Custo', pre='R$ ', de=0, ate=15000, dur=1.4, acima='gastavam', abaixo='muito dinheiro', fx=[{'tipo':'dinheiro','t':.6,'x':960,'y':520,'n':8}])
t0 = W('equipamento', 33); cena(t0, 'icones', titulo='Equipamento', itens=[{'icone':'camera','rotulo':'Câmera'},{'icone':'mic','rotulo':'Microfone'},{'icone':'computador','rotulo':'Computador'}], em=rel(t0, W('camera',33)+.1, W('microfone',33), W('computador',34)))
t0 = W('editor', 36); cena(t0, 'icones', titulo='Equipe', itens=[{'icone':'editor','rotulo':'Editor'},{'icone':'marca','rotulo':'Designer'},{'icone':'roteiro','rotulo':'Roteirista'}], em=rel(t0, t0+.1, W('design',37), W('roteirista',38)))
t0 = W('estrutura', 40); cena(t0, 'palavra', texto='ESTRUTURA', sub='muito grande e cara')
t0 = W('youtubers', 44); cena(t0, 'youtube', pagina='assistir', video={'titulo':'Quanto eu gastei pra fazer UM vídeo','canal':'Diário do Criador','views':1.6,'quando':'há 2 anos'}, capa={'estilo':'vermelho','num':'R$ 15 MIL','txt':'Quanto custa<br>um vídeo?','dur':'14:20'}, itens=VC)
t0 = W('10', 47); cena(t0, 'numero', valor='R$ 10 mil', troca=[{'em':r(W('15',47), t0),'valor':'R$ 15 mil'}], acima='até', abaixo='por vídeo elaborado', fx=[{'tipo':'dinheiro','t':r(W('15',47), t0)+.2,'x':960,'y':520,'n':7}])
# ---------------- HOJE (virada, 52–92 s) ----------------
t0 = W('hoje', 52); cena(t0, 'compara', a={'icone':'equipe','rotulo':'Antes','texto':'Equipe inteira','tag':'R$ 15 mil'}, b={'icone':CL,'rotulo':'Hoje','texto':'Inteligência artificial','tag':'rápido e barato'}, meio='→')
t0 = W('sem gastar', 55); cena(t0, 'icones', itens=[{'icone':'raio','rotulo':'Mais rápido','selo':'ok'},{'icone':'dinheiro','rotulo':'Sem gastar muito','selo':'ok'}], em=rel(t0, t0, t0+.3))
t0 = W('plano', 62); cena(t0, 'icones', itens=[{'icone':'celular','rotulo':'Aplicativo de IA'},{'icone':'dinheiro','rotulo':'Plano mensal'}], em=rel(t0, t0+.1, W('aplicativo',63)))
t0 = W('principal', 68); cena(t0, 'logo', ent='orbe', icone=CL, nome='Claude', sub='o principal aplicativo')
t0 = W('funcionario', 72); cena(t0, 'compara', a={'icone':'usuario','rotulo':'','texto':'Um funcionário seu'}, b={'icone':CL,'rotulo':'','texto':'Claude'}, meio='=')
t0 = W('tudo pra voce', 75); cena(t0, 'caderno', titulo='Ele faz por você', itens=['Pesquisa','Roteiro','Edição','Capa'], marca='check', em=[.3,.9,1.5,2.1], cps=14)
t0 = W('curso', 78); cena(t0, 'titulo', rotulo='Ao longo do curso', titulo='O que ele faz', sub='e o que ele não faz')
t0 = W('consegue fazer tudo', 83); cena(t0, 'palavra', texto='TUDO')
t0 = W('criador', 87); cena(t0, 'icones', itens=[{'icone':'usuario','rotulo':'Criador de conteúdo'},{'icone':'camera','rotulo':'Mostrar o rosto','selo':'x'}], em=rel(t0, t0+.1, W('rosto',89)-.3))
t0 = W('mais facil', 92); cena(t0, 'palavra', texto='MAIS FÁCIL')
# ---------------- MEU EXEMPLO (93–117 s) ----------------
t0 = W('exemplo', 93); cena(t0, 'titulo', rotulo='Exemplo real', titulo='Como eu criava')
t0 = W('marketing', 98); cena(t0, 'numero', icone='grafico', rotulo='Marketing digital', valor='+6 anos', abaixo='criando conteúdo')
t0 = W('diferenca', 105); cena(t0, 'compara', a={'icone':'relogio','rotulo':'Antes','texto':'o dia inteiro','tag':'lento'}, b={'icone':CL,'rotulo':'Hoje','texto':'muito mais rápido','tag':'IA'}, meio='→', meioSub='diferença grande')
t0 = W('tempo', 108); cena(t0, 'icones', itens=[{'icone':'relogio','rotulo':'Mais tempo'},{'icone':'alvo','rotulo':'Foco em outras coisas'},{'icone':'dinheiro','rotulo':'Mais dinheiro'}], em=rel(t0, t0+.1, W('focar',111), W('dinheiro',114)),
                         fx=[{'tipo':'dinheiro','t':r(W('dinheiro',114), t0)+.3,'x':1400,'y':520,'n':6}])
# ---------------- ANTES · PASSO 01: ROTEIRO (116–152 s) ----------------
t0 = W('como que', 116); cena(t0, 'palavra', texto='Antes', sub='como funcionava', tam=200)
t0 = W('primeiro passo', 117); cena(t0, 'caderno', titulo='Passo 01: o roteiro', itens=['Criar o roteiro do vídeo'], em=[r(W('criar o roteiro', 118), t0)], cps=16)
t0 = W('procurar', 120); cena(t0, 'youtube', pagina='busca', busca='documentário de marcas', cps=22, itens=VC, clica=2, emClique=r(W('assistir',124), t0)-.3)
t0 = W('assistir',124); cena(t0, 'ytvideo', video=DV('fabrica'), titulo='Desabou: a queda da marca', canal='Documentários BR', views=.65, quando='há 3 anos')
t0 = W('transcrever', 126); cena(t0, 'yttransc', video=DV('fabrica'), titulo='Desabou: a queda da marca', canal='Documentários BR', emAbrir=.4, emCopiar=r(W('pegar alguns', 127), t0)+.3,
     linhas=['Em 1948, dois irmãos brigaram','e dividiram a fábrica da família.','Cada um abriu a sua marca','do outro lado do rio.','Por décadas, as duas cidades','viveram essa rivalidade.','Mas uma decisão mudou tudo…'])
t0 = W('modificar', 129); cena(t0, 'caderno', titulo='Meu roteiro', itens=['Gancho: ninguém esperava isso…','Parte 1: a briga dos irmãos','Parte 2: a virada','Final: o que mudou'],
                                 em=rel(t0, t0+.3, W('mudava', 133), W('escrita', 134.3)-.2, W('escrita', 134.3)+1.0), cps=22)
t0 = W('copiada', 135.5); cena(t0, 'icones', itens=[{'icone':'arquivo','rotulo':'Roteiro copiado','selo':'x'},{'icone':'roteiro','rotulo':'Roteiro reescrito','selo':'ok'}], em=[0,.4])
t0 = W('google', 137); cena(t0, 'google', busca='história da marca alemã', cps=19, cliques=rel(t0, W('entrando',139), W('pesquisa por',141), W('juntando',143)))
t0 = W('juntando', 145.3); cena(t0, 'fluxo', itens=[{'icone':'youtube','rotulo':'Vídeos'},{'icone':'google','rotulo':'Sites'},{'icone':'roteiro','rotulo':'Estrutura do vídeo'}], iw=380, em=[0,.35,.7])
t0 = W('tres', 147); cena(t0, 'numero', icone='relogio', rotulo='um roteiro', valor='3 a 4 h', abaixo='só no roteiro')
# ---------------- ANTES · PASSO 02: EDIÇÃO (152–209 s) ----------------
t0 = W('edicao', 152); cena(t0, 'editor', clipes=[{'video':DV('fabrica')},{'video':DV('loja-roupas')},{'video':DV('navio-container')},{'video':DV('estoque-galpao')},{'video':DV('praia-por-do-sol')}],
                              em=[.6,1.6,2.6,3.6,4.6])
t0 = W('basico', 159); cena(t0, 'icones', titulo='Vídeo básico', itens=[{'icone':'imagem','rotulo':'Fotos','selo':'ok'},{'icone':'filme','rotulo':'Vídeos','selo':'ok'}], em=rel(t0, W('fotos',160), W('videos',161)))
t0 = W('nao era', 163); cena(t0, 'estilos', titulo='Não era assim', itens=[{'video':EST('dinamico-b'),'rotulo':'Edição elaborada'},{'video':EST('3d-b'),'rotulo':'3D'},{'video':EST('2d-b'),'rotulo':'Efeitos dinâmicos'}],
                              em=rel(t0, W('edicao',164)-.1, W('3d',165), W('efeitos',166)), selos=['x','x','x'], emSelos=rel(t0, W('edicao',164)+.4, W('3d',165)+.4, W('efeitos',166)+.5))
t0 = W('padrao', 168); cena(t0, 'palavra', texto='PADRÃO')
t0 = W('ilustracoes', 171); cena(t0, 'youtube', pagina='busca', busca='documentário curiosidades', cps=17, itens=VC[2:]+VC[:2], clica=1, emClique=r(W('canais',177), t0)-.3)
t0 = W('canais', 177); cena(t0, 'ytvideo', video=DV('navio-container'), titulo='O navio que parou o mundo', canal='Documentários BR', views=1.7, quando='há 2 anos')
t0 = W('editar', 182); cena(t0, 'editor', clipes=[{'video':DV('navio-container')},{'video':DV('estoque-galpao')}], em=[.3,1.4], foco=[{'t':.3,'x':960,'y':360,'s':1.2}])
t0 = W('foto', 185); cena(t0, 'google', busca='navio container porto', cps=22, emImagens=1.05, imgs=FOTO[:8], escolhaImg=1, emEscolhaImg=1.7, foco=[{'t':.1,'x':860,'y':175,'s':1.5},{'t':1.0,'x':960,'y':540,'s':1.0}])
t0 = W('editor', 187); cena(t0, 'editor', clipes=[{'img':FOTO[1]},{'video':DV('navio-container')},{'img':FOTO[0]},{'video':DV('fabrica')},{'img':FOTO[3]},{'video':DV('praia-por-do-sol')}],
                              em=rel(t0, t0+.7, W('parte',188)+.6, W('ouvir',190), W('ilustracao',193), W('pesquisando',195)-.6, W('pesquisando',195)+.4), relogio={'de':0,'ate':8,'suf':' h','ini':.5,'dur':8.5})
t0 = W('9', 196); cena(t0, 'numeros', itens=[{'rotulo':'Vídeo','de':0,'ate':10,'suf':' min'},{'rotulo':'Trabalho','de':0,'ate':8,'suf':' h'}], dur=3)
t0 = W('dois dias', 205); cena(t0, 'calendario', mes='Dezembro', ano=2020, inicio=2, dias=31, marcas=[{'dia':14,'t':.3},{'dia':15,'t':.8,'rotulo':'2 dias pra um vídeo elaborado','circulo':True}])
# ---------------- ANTES · PASSO 03: CAPA (209–244 s) ----------------
t0 = W('capa', 209); cena(t0, 'titulo', rotulo='Antes · Passo 03', titulo='A capa do vídeo')
t0 = W('aia', 211); cena(t0, 'icones', itens=[{'icone':'cerebro','rotulo':'IA para capas','selo':'x'}], em=[.1])
t0 = W('efeitos', 215); cena(t0, 'capaeditor', camadas=[{'tipo':'fundo','nome':'Fundo','estilo':'noite'},{'tipo':'img','img':FOTO[1],'x':40,'y':60,'w':600,'h':490,'nome':'Foto'},{'tipo':'texto','txt':'O NAVIO<br>PAROU?','x':650,'y':180,'w':420,'tam':88,'nome':'Título'},{'tipo':'textura','nome':'Textura'},{'tipo':'seta','x':520,'y':330,'w':160,'nome':'Seta'},{'tipo':'brilho','nome':'Brilho'}],
                               em=rel(t0, t0+.4, t0+1.4, t0+2.4, W('textura',219), W('efeito',220), W('capinhas',222)))
t0 = W('photoshop', 224); cena(t0, 'logo', ent='orbe', icone=PS, nome='Photoshop', sub='quem não sabia, não tinha esse estilo')
t0 = W('eu nao mexia', 229); cena(t0, 'icones', itens=[{'icone':'usuario','rotulo':'Eu'},{'icone':PS,'rotulo':'Photoshop','selo':'x'}], em=rel(t0, t0+.1, t0+.4))
t0 = W('padrao', 233); cena(t0, 'youtube', pagina='inicio', itens=VC, escolha=0, emEscolha=r(W('legal',234), t0))
t0 = W('complicado', 240); cena(t0, 'palavra', texto='COMPLICADO')
# ---------------- HOJE, COM IA (244–366 s) ----------------
t0 = W('o que mudou', 244); cena(t0, 'titulo', ent='orbe', rotulo='Hoje, com IA', titulo='O que mudou?')
t0 = W('resumo', 246); cena(t0, 'palavra', texto='Resumo', sub='bem rápido', tam=200)
t0 = W('explicar', 250); cena(t0, 'claudeapp', pedido='Meu canal é do nicho de futebol. Me ajuda a criar vídeos?', cps=34, passos=['Entendendo o seu nicho'], saida={'tipo':'texto','linhas':['Claro! Para o seu canal de futebol eu posso:','• achar os vídeos que estão viralizando','• escrever o roteiro no seu formato','• montar a edição, a capa e o título']})
t0 = W('aula explicando', 254); cena(t0, 'caderno', titulo='Próximas aulas, passo a passo', itens=['Roteiro','Vídeo','Tudo mais'], marca='check', em=rel(t0, W('roteiro',259)-.3, W('video',259)-.1, W('tudo mais', 260)))
t0 = W('resumo', 261); cena(t0, 'palavra', texto='Só um resumo', tam=170)
t0 = W('nicho', 264); cena(t0, 'logo', icone='nicho', nome='Seu nicho')
t0 = W('futebol', 266); cena(t0, 'logo', icone='bola', nome='Nicho: futebol')
t0 = W('pesquisa no', 271); cena(t0, 'youtube', pagina='busca', busca='futebol', cps=12, itens=VF)
t0 = W('algoritmo', 274); te = r(W('apareceu',283), t0)+.6; cena(t0, 'youtube', pagina='inicio', itens=[VF[2],VF[1],VF[0],VF[5],VF[3],VF[4]], chips=['Tudo','Futebol','Gols','Resenha','Clássicos','Ao vivo'], escolha=1, emEscolha=te,
                                foco=[{'t':r(W('sempre',281), t0),'x':960,'y':600,'s':1.12,'d':1.6},{'t':te+.35,'x':960,'y':470,'s':1.75}], fx=[{'tipo':'views','t':te+.5,'de':0,'ate':1000000,'x':1340,'y':300}])
t0 = W('modelar', 290); cena(t0, 'palavra', texto='MODELAR', sub='não é copiar')
t0 = W('mandar pra', 293); cena(t0, 'arrastar', pasta='Downloads', arquivos=[{'nome':'video-viral.mp4','video':CN('gol-rede')},{'nome':'capa.jpg','img':VF[1]['img']}], em=[.5], titulo='Analise este vídeo pra mim')
t0 = W('modelo', 296); cena(t0, 'claudeapp', pedido='Analise este vídeo e faça um modelo para o meu canal. Não é para copiar.', cps=40, anexo={'video':CN('gol-rede')}, passos=['Assistindo o vídeo','Analisando o tipo de roteiro','Criando a sua versão'])
t0 = W('pra pegar', 299.5); cena(t0, 'icones', itens=[{'icone':'filme','rotulo':'Referência','selo':'ok'},{'icone':'arquivo','rotulo':'Copiar','selo':'x'}], em=rel(t0, t0+.1, W('tipo de roteiro',301)))
t0 = W('versao sua', 305); cena(t0, 'compara', a={'icone':'filme','rotulo':'Vídeo que deu certo','texto':'Referência'}, b={'icone':'roteiro','rotulo':'Seu canal','texto':'Sua versão'}, meio='→')
t0 = W('pesquisa pelo', 310); cena(t0, 'claudeapp', pedido='Procure os vídeos mais virais do nicho de futebol no YouTube.', cps=36, passos=['Abrindo o YouTube','Pesquisando: futebol'])
t0 = W('entrar no youtube', 316); cena(t0, 'youtube', pagina='busca', agente=True, busca='futebol', cps=10, itens=VF, filtro='Últimas 3 semanas', emFiltro=r(W('filtrar',320), t0),
                                        destaques=[{'i':0,'t':r(W('dois',328), t0)},{'i':1,'t':r(W('um milhao',326), t0)},{'i':2,'t':r(W('atras',330), t0)}])
t0 = W('garantido', 334); cena(t0, 'icones', itens=[{'icone':'grafico','rotulo':'Provável','selo':'ok'},{'icone':'estrela','rotulo':'Garantido','selo':'x'}], em=[0,.5])
t0 = W('esse video deu', 336); cena(t0, 'claudeapp', pedido='Procure os vídeos mais virais do nicho de futebol no YouTube.', emPedido=0, emEnvio=.02, passos=['Abrindo o YouTube','Pesquisando: futebol','Filtrando: últimas 3 semanas','Ordenando por visualizações'], emPassos=[.05,.1,.15,.2],
                                     saida={'tipo':'videos','itens':VF[:3],'em':rel(t0, t0+.4, W('esse video deu',338), W('tanto',340))}, foco=[{'t':.2,'x':920,'y':620,'s':1.25}])
t0 = W('perdendo', 345); cena(t0, 'compara', a={'icone':'relogio','rotulo':'Antes','texto':'Horas procurando'}, b={'icone':CL,'rotulo':'Hoje','texto':'A IA procura'}, meio='→')
t0 = W('tema', 350); cena(t0, 'logo', icone='estrela', nome='Tema do vídeo')
t0 = W('roteiro do seu', 356); cena(t0, 'claudeapp', pedido='Crie o roteiro desse tema no formato do meu canal.', cps=40, passos=['Lendo o vídeo de referência','Escrevendo a sua versão'], saida={'tipo':'texto','linhas':['<b>Roteiro — Quem é Yamal</b>','[0:00] Gancho: “Ninguém acreditava…”','[0:15] O menino da periferia','[1:30] A estreia aos 15 anos']})
t0 = W('nao pode copiar', 359); cena(t0, 'caderno', titulo='O roteiro', itens=['Copiar o roteiro', 'Fazer a sua versão'], marca='check', destaque=1, emDestaque=r(W('versao sua',362), t0)+.6, em=rel(t0, t0+.2, W('versao sua',362)-.2), cps=18)
# ---------------- HOJE · EDIÇÃO (366–448 s) ----------------
t0 = W('parte da edicao', 366); cena(t0, 'titulo', rotulo='Hoje · Edição', titulo='Vídeo de referência')
t0 = W('video de referencia', 370); cena(t0, 'ytvideo', video=DV('premiacao-surfe'), titulo='A marca de surfe que dominou o mundo', canal='Mundo Curioso', views=2.4, quando='há 2 anos')
t0 = W('quero fazer o estilo', 375); cena(t0, 'claudeapp', pedido='Quero o estilo de edição igual ao deste vídeo.', cps=34, anexo={'video':DV('premiacao-surfe')}, passos=['Assistindo frame a frame','Mapeando música, transições e efeitos'])
t0 = W('frame', 379); cena(t0, 'tempo', imgs=[QD('disruptivo/premiacao-surfe', n) for n in (5,15,25,35,45,55,65,75,85,90)], topo='ela aprende', valor='Frame a frame', total=360, dur=3)
t0 = W('musica', 381); cena(t0, 'icones', itens=[{'icone':'musica','rotulo':'Música'},{'icone':'filme','rotulo':'Transição'},{'icone':'onda','rotulo':'Efeitos sonoros'}], em=rel(t0, t0+.1, W('transicao',382), W('efeito',383)))
t0 = W('aplicar', 387); cena(t0, 'mesa3d', video=CN('reporter-estadio'), titulo='O clássico que ninguém esqueceu', canal='Seu canal', inscritos='12 mil inscritos', rotulo='o estilo aplicado no seu vídeo')
t0 = W('jogadas', 391); cena(t0, 'estilos', titulo='Estilo do seu canal', itens=[{'video':CN('gol-rede'),'rotulo':'Jogadas'},{'video':CN('pai-e-jogador'),'rotulo':'Jogadores'},{'video':EST('2d-b'),'rotulo':'Ilustrações'}],
                                em=rel(t0, t0+.1, W('pessoa',394), W('ilustracao',397)))
t0 = W('baixar o video', 400); cena(t0, 'youtube', pagina='assistir', video=VF[1], capa={'img':VF[1]['img']}, itens=VF, acao='link', emAcao=r(W('baixar',402), t0)+.2)
t0 = W('mais legal', 405); cena(t0, 'palavra', texto='O mais legal', tam=180)
t0 = W('manda os arquivos', 410); cena(t0, 'claudeapp', pedido='Me mande os arquivos que eu preciso para você construir o vídeo.', cps=38, passos=['Pesquisando no YouTube','Separando os trechos'],
                                      saida={'tipo':'links','itens':['Lance 1 — youtu.be/…','Lance 2 — youtu.be/…','Entrevista do técnico — youtu.be/…','Torcida no estádio — youtu.be/…','Foto do estádio (PNG)'],'em':rel(t0, W('link por link',415), W('link por link',415)+.4, W('pesquisa no',417), W('todos',419), W('precisar',420))},
                                      foco=[{'t':1.0,'x':900,'y':900,'s':1.35},{'t':r(W('link por link',415), t0)-.5,'x':900,'y':650,'s':1.12}])
t0 = W('copiar esse link', 422); cena(t0, 'fluxo', itens=[{'icone':'link','rotulo':'Copiar link'},{'icone':'download','rotulo':'Baixar'},{'icone':CL,'rotulo':'Mandar'}], iw=360, em=rel(t0, t0, W('baixar',423), W('mandar',424)))
t0 = W('tanto', 425.5); cena(t0, 'arrastar', pasta='Downloads', titulo='Os arquivos do vídeo',
     arquivos=[{'nome':'lance-1.mp4','video':CN('gol-rede')},{'nome':'lance-2.mp4','video':CN('clausula-dortmund')},{'nome':'entrevista.mp4','video':CN('empresaria-depoimento')},{'nome':'estadio.png','img':FOTO[6]},{'nome':'jogador.png','img':FOTO[8]},{'nome':'musica.mp3'}],
     em=rel(t0, t0+.4, t0+1.3, W('fotos', 428)-.2, W('png', 429)-.3, W('png', 429)+.6, W('musica', 433)-.4))
t0 = W('logo', 439); cena(t0, 'icones', titulo='A sua marca', itens=[{'icone':'marca','rotulo':'Logo do canal'},{'icone':'imagem','rotulo':'Marca d’água'}], em=rel(t0, t0+.1, W('marca',440)))
t0 = W('construir tudo', 444); cena(t0, 'pasta', rotulo='meu-video', arquivos=['lances.mp4','fotos.png','musica.mp3','logo.png'])
# ---------------- VOZ (448–465 s) ----------------
t0 = W('nao gera voz', 448); cena(t0, 'icones', itens=[{'icone':CL,'rotulo':'Claude'},{'icone':'mic','rotulo':'Gerar voz','selo':'x'}], em=rel(t0, t0+.1, t0+.5))
t0 = W('eleven', 451); cena(t0, 'logo', ent='orbe', icone=EL, nome='ElevenLabs', sub='cria a narração')
t0 = W('roteiro jogando', 453); cena(t0, 'vozia', modo='tts', texto='Ninguém acreditava naquele menino de 15 anos…', emTexto=.2, cps=40, emGerar=r(W('criar voz', 456), t0), voz=0)
t0 = W('baixa', 457); cena(t0, 'arrastar', pasta='Downloads', titulo='Tudo junto para criar o vídeo', arquivos=[{'nome':'narracao.mp3'},{'nome':'lance-1.mp4','video':CN('gol-rede')},{'nome':'estadio.png','img':FOTO[6]},{'nome':'logo.png'}],
                                 em=rel(t0, t0+.4, W('joga tudo', 459)+.2, W('arquivos', 459)-.3, W('arquivos', 459)+.3))
t0 = W('video perfeito', 462); cena(t0, 'ytvideo', video=CN('reporter-estadio'), titulo='O menino que ninguém acreditava', canal='Seu canal', views=1.2, quando='há 2 dias')
# ---------------- FECHO (469–502 s) ----------------
t0 = W('incrivel', 469); cena(t0, 'palavra', texto='INCRÍVEL', sub='o que a IA faz hoje')
t0 = W('tranquilo', 475); cena(t0, 'logo', icone='ok', nome='Pode ficar tranquilo')
t0 = W('editor', 477); cena(t0, 'icones', itens=[{'icone':'editor','rotulo':'Editor','selo':'x'},{'icone':CL,'rotulo':'Só o Claude','selo':'ok'}], em=rel(t0, t0+.1, W('cloud',482)))
t0 = W('baixar', 484); cena(t0, 'fluxo', itens=[{'icone':'youtube','rotulo':'Exemplo'},{'icone':'download','rotulo':'Baixar'},{'icone':CL,'rotulo':'Mandar pro Claude'}], iw=400, em=rel(t0, t0-.4, t0+.1, W('mandar',486)))
t0 = W('celular', 489); cena(t0, 'logo', icone='celular', nome='Até pelo celular')
t0 = W('era isso', 496); cena(t0, 'titulo', rotulo='Até a', titulo='Próxima aula', sub='a facilidade de criar conteúdo hoje')
fim = PAL[-1]['e']

C.sort(key=lambda c: c['t'])
for a, b in zip(C, C[1:]):
    if b['t'] - a['t'] < 1.4: print('AVISO cena curta', a['t'], a['tipo'], '→', b['t'], b['tipo'])
for c in C:
    if isinstance(c.get('em'), list): c['em'] = [max(0, x) for x in c['em']]
dur = round(fim + 2.5, 2)
R = {'base': '../', 'cfg': {'trK':1.4}, 'audio': PJ + 'audio/narracao.mp3', 'duracao': dur, 'cenas': C,
     'aula': {'nome':'A facilidade de criar conteúdo hoje', 'numero':1, 'ini':4.4, 'ate':10.5},
     'som': {'trilhas': [{'t':0,'nome':'abertura','db':-15},{'t':W('porque se a gente', 15),'nome':'aula','db':-30,'xf':3.0},{'t':W('era isso', 496),'nome':'abertura','db':-13,'xf':1.0}],
             'cortes': [{'t':W('estrutura',40),'dur':.6},{'t':W('complicado',240),'dur':.6}],
             'sfx': [{'t':W('o que mudou',244)-1.6,'nome':'riser','db':-22},
                     {'t':W('video perfeito',462)+1.0,'nome':'ding','db':-17}]}}
open(os.path.join(AQUI, '..', 'roteiro.js'), 'w').write('// Gerado por build/roteiro.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
ds = [b['t'] - a['t'] for a, b in zip(C, C[1:])]
print(f'{len(C)} cenas em {dur:.0f} s; média {sum(ds)/len(ds):.1f} s; maiores:', sorted([(round(d,1), C[i]['t'], C[i]['tipo']) for i, d in enumerate(ds)], reverse=True)[:8])
