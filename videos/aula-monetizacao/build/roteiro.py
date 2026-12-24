"""Gera videos/aula-monetizacao/roteiro.js (edição grid1; a versão grid2 fica em build/roteiro_grid2.py) a partir das palavras (palavras.json).
Cada cena fica ancorada numa palavra da fala; a peça entra ~0,4 s antes (LEAD). Refeita em grid1 em 24/12/2026 com as correções novas (paleta do curso, abertura, nome da aula, ilustrar ao máximo, sons de certo/errado)."""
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
            if _tent == 0 and p['s'] - depois > 25: print(f'AVISO âncora longe: {palavra!r} pedida em {depois} achada em {p["s"]}')
            return round(max(0, p['s'] - lead), 2)
    if _tent < 3:
        return W(palavra, depois - 4, lead, _tent + 1)
    raise ValueError(f'palavra não encontrada: {palavra} depois de {depois}')

CAP = json.load(open(os.path.join(AQUI, '..', '..', '..', 'cerebro-aula', 'capas', 'capas.json')))
F = {os.path.basename(c['arquivo'])[:-4]: c['arquivo'] for c in CAP['futebol']}
K = {os.path.basename(c['arquivo'])[:-4]: c['arquivo'] for c in CAP['curiosidade']}
# vídeos para as telas do YouTube: capas do usuário (cerebro-aula/capas), títulos e números ilustrativos
VF = [{'titulo':'Quem é Yamal?','canal':'Seu canal','views':1.2,'quando':'há 2 semanas','img':F['quem-e-yamal']},
      {'titulo':'O fim do City?','canal':'Seu canal','views':.84,'quando':'há 3 semanas','img':F['o-fim-do-city']},
      {'titulo':'A briga feia no vestiário','canal':'Seu canal','views':.51,'quando':'há 1 mês','img':F['briga-feia']},
      {'titulo':'Grêmio e Inter na Série B','canal':'Seu canal','views':.43,'quando':'há 1 mês','img':F['serie-b-gremio-inter']},
      {'titulo':'Por que os clubes têm esse nome?','canal':'Seu canal','views':.95,'quando':'há 2 meses','img':F['por-que-tem-esse-nome']},
      {'titulo':'O fim na seleção de Portugal','canal':'Seu canal','views':.67,'quando':'há 2 meses','img':F['fim-portugal']}]
VK = [{'titulo':'Orkut: o renascimento?','canal':'Seu canal','views':1.4,'quando':'há 1 semana','img':K['orkut-renascimento']},
      {'titulo':'A crise bilionária do banco','canal':'Seu canal','views':.9,'quando':'há 2 semanas','img':K['crise-bilionaria-banco']},
      {'titulo':'Acabou! O fim do jornal','canal':'Seu canal','views':.62,'quando':'há 1 mês','img':K['acabou-jornal-extra']},
      {'titulo':'Desabou: a queda da marca','canal':'Seu canal','views':1.1,'quando':'há 3 semanas','img':K['desabou-puma']},
      {'titulo':'O pior filme da Marvel','canal':'Seu canal','views':.77,'quando':'há 1 mês','img':K['pior-filme-marvel']}]
ADS = [{'titulo':'Como configurar o pagamento do AdSense','canal':'Tutorial Fácil','views':.38,'quando':'há 4 meses','capa':{'estilo':'verde','txt':'AdSense<br>passo a passo'}},
       {'titulo':'Código PIN do AdSense: como receber','canal':'Canal Dicas','views':.21,'quando':'há 6 meses','capa':{'estilo':'azul','txt':'Código<br>PIN'}},
       {'titulo':'Primeiro pagamento do YouTube','canal':'Criador Iniciante','views':.56,'quando':'há 3 meses','capa':{'estilo':'laranja','num':'US$ 100','txt':'Primeiro<br>saque'}},
       {'titulo':'Monetização: tudo o que mudou','canal':'Tutorial Fácil','views':.44,'quando':'há 2 semanas','capa':{'estilo':'vermelho','txt':'Regras<br>novas'}}]

C = []
N = [0]
def cena(t, tipo, ent=None, **k):
    """grid1: entradas subir/feixe alternadas (o comparador mede a transição curta)"""
    N[0] += 1
    if ent is None: ent = 'subir' if N[0] % 2 else 'feixe'
    k['t'] = t; k['tipo'] = tipo; k['ent'] = ent; C.append(k); return t
def rel(t0, *ts): return [round(t - t0, 2) for t in ts]
def r(t, t0): return round(t - t0, 2)
FORMAS = [{'icone':'olho','rotulo':'Visualizações'},{'icone':'loja','rotulo':'Vender produtos'},{'icone':'coroa','rotulo':'Seja membro'},{'icone':'maos','rotulo':'Parcerias'}]
HU, RO = 'img:logos/husky.png', 'logo:logos/remessa-online.png'

# ---------------- GANCHO (0–22 s) ----------------
cena(0, 'viewsgrana', ent='corte', video='videos-usuario/canetando/gol-rede.mp4', titulo='O gol que ninguém esperava', de=12000, ate=1240000, rpm=1.1, fxEm=[], fx=[{'tipo':'dinheiro','t':1.2,'x':1480,'y':430,'n':7},{'tipo':'dinheiro','t':2.9,'x':1480,'y':430,'n':7}])
t0 = W('nessa aula', 5); cena(t0, 'titulo', ent='feixe', rotulo='Aula de monetização', titulo='Como ganhar no YouTube', sub='mais de uma renda com o seu canal')
t0 = W('somente', 9); cena(t0, 'icones', itens=[{'icone':'olho','rotulo':'Só visualizações','selo':'x'},{'icone':'dinheiro','rotulo':'Mais de uma renda','selo':'ok'}], em=[0,.5])
t0 = W('ensinar', 11); cena(t0, 'icones', titulo='Nesta aula', itens=FORMAS, tam=200, em=rel(t0, t0+.4, t0+.9, t0+1.4, t0+1.9))
t0 = W('lucrar', 16); cena(t0, 'ladoalado', a={'icone':'olho','rotulo':'Só visualizações','valor':'1×'}, b={'icone':'dinheiro','rotulo':'Várias rendas','valor':'2×','cor':'verde','sub':'o faturamento dobra'}, em=rel(t0, t0+.15, W('dobrar',20)-.2), fx=[{'tipo':'dinheiro','t':r(W('dobrar',20), t0)+.2,'x':1400,'y':520,'n':8}])

# ---------------- VISUALIZAÇÕES E REQUISITOS (22–136 s) ----------------
t0 = W('bom para comecar', 21); cena(t0, 'youtube', pagina='inicio', itens=VF, escolha=0, emEscolha=r(W('como vocês',25), t0)+.6)
t0 = W('canal novo', 28); cena(t0, 'fluxo', itens=[{'icone':'youtube','rotulo':'Canal novo'},{'icone':'ok','rotulo':'Requisitos'},{'icone':'dinheiro','rotulo':'Monetização'}], iw=380, em=rel(t0, t0+.3, W('requisitos',33), W('youtube entrega',36)))
t0 = W('focar', 37); cena(t0, 'icones', titulo='Formas de ganhar no YouTube', itens=[{'icone':'olho','rotulo':'Visualizações','selo':'ok','emSelo':r(W('vou focar',48), t0)},{'icone':'usuario','rotulo':'Fãs'},{'icone':'loja','rotulo':'Produtos'}],
                       em=rel(t0, t0+.2, W('fas',41), W('vendendo',46)))
t0 = W('monetizar do youtube', 50); cena(t0, 'ytstudio', canal='Seu canal', verde=True,
     itens=[{'rotulo':'Inscritos','atual':1000,'meta':1000,'unid':'inscritos'},{'rotulo':'Horas de exibição públicas (12 meses)','atual':4000,'meta':4000,'unid':'horas assistidas'}],
     em=rel(t0, W('mil inscritos',51), W('4 mil horas',54)))
t0 = W('detalhe', 57); cena(t0, 'palavra', texto='ATENÇÃO', sub='um detalhe muito importante')
t0 = W('a partir do dia', 60); cena(t0, 'calendario', mes='Fevereiro', ano=2027, inicio=1, dias=28, marcas=[{'dia':1,'t':r(W('fevereiro',61), t0)+.3,'rotulo':'requisitos mudam','circulo':True}])
t0 = W('bater mil', 67); cena(t0, 'ytstudio', canal='Seu canal', verde=True, itens=[{'rotulo':'Inscritos','atual':1000,'meta':1000,'unid':'inscritos'},{'rotulo':'Horas de exibição públicas (12 meses)','de':4000,'atual':4000,'meta':4000,'unid':'horas assistidas','muda':{'t':r(W('8 mil',69), t0),'meta':8000}}],
     em=[.1,.2], aviso={'t':r(W('dobraram',73), t0),'txt':'A partir de 1º de fevereiro de 2027: 8.000 horas (o dobro)'}, foco=[{'t':.2,'x':1120,'y':560,'s':1.25}])
t0 = W('shorts', 77); cena(t0, 'estilos', vertical=True, titulo='Shorts', itens=[{'video':'videos-usuario/estilos/2d-a-v.mp4','rotulo':'Short'},{'video':'videos-usuario/estilos/3d-a-v.mp4','rotulo':'Short'},{'video':'videos-usuario/estilos/dinamico-a-v.mp4','rotulo':'Short'}], em=[.2,.5,.8])
t0 = W('precisar', 80.5); cena(t0, 'caderno', titulo='Shorts', itens=['1.000 inscritos','20 milhões de visualizações'], marca='check', em=rel(t0, W('mil seguidores',81), W('20 milhoes',83)))
t0 = W('antes era', 86); cena(t0, 'ladoalado', titulo='Views em Shorts', a={'icone':'shorts','rotulo':'Antes','valor':'10 mi'}, b={'icone':'shorts','rotulo':'Agora','valor':'20 mi','cor':'verde','sub':'o dobro'}, risca=True, em=rel(t0, t0+.1, W('20 milhoes',88)-.2))
t0 = W('assustado', 91); cena(t0, 'palavra', texto='PARECE MUITO?', tam=140, sub='não é tão difícil')
t0 = W('se um', 98.3); cena(t0, 'ytcanal', canal='Seu canal', handle='seucanal', inscritos='3 mil inscritos', nvideos='24 vídeos', paleta=3, itens=VF[:4], viral={'i':1,'t':r(W('dois videos',99.3), t0)-.3,'de':.002,'ate':.1,'dur':1.6})
t0 = W('ou que seja', 101); cena(t0, 'cartoes', imgs=[VK[0]['img'],VK[3]['img'],VK[1]['img']], cw=540, ch=304, legendas=['30 mil views','50 mil views','30 mil views'])
t0 = W('contabilizar', 106); cena(t0, 'mesa3d', video='videos-usuario/canetando/pai-e-jogador.mp4', titulo='Como o técnico prendeu o craque num time que pode cair', canal='Seu canal', inscritos='215 mil inscritos',
     capas=[VF[0]['img'],VF[1]['img'],VF[2]['img'],VF[4]['img']], rotulo='assistindo até o final', emZoom=2.6)
t0 = W('isso e o que', 112); cena(t0, 'numero', icone='relogio', rotulo='Horas assistidas', de=0, ate=4000, dur=2.2, suf=' h', acima='horas assistidas', abaixo='bate rapidinho', cor='#22c55e')
t0 = W('tudo depende', 117); cena(t0, 'icones', titulo='Depende do seu conteúdo', itens=[{'icone':'ok','rotulo':'Bom','selo':'ok'},{'icone':'x','rotulo':'Ruim','selo':'x'}], em=rel(t0, W('se ele e bom',119), W('ruim',120)))
t0 = W('duracao', 125); cena(t0, 'duracao', video='videos-usuario/disruptivo/navio-container.mp4', titulo='Documentário completo: o navio que parou o mundo', tempos=[{'em':0,'seg':480,'rotulo':''},{'em':r(W('uma hora',129.8), t0),'seg':3600,'rotulo':'1 hora'},{'em':r(W('40 minutos',131), t0),'seg':2400,'rotulo':'40 minutos'},{'em':r(W('documentario',131.8), t0),'seg':5400,'rotulo':'documentário'}])

t0 = W('bem mais rapido', 134); cena(t0, 'palavra', texto='BEM MAIS RÁPIDO', tam=150, sub='as horas assistidas')

# ---------------- RECEBER O DINHEIRO (136–320 s) ----------------
t0 = W('sacando', 137); cena(t0, 'titulo', ent='orbe', rotulo='Parte 02', titulo='Como sacar o dinheiro')
t0 = W('conta no', 142); cena(t0, 'fluxo', itens=[{'icone':'youtube','rotulo':'YouTube'},{'icone':'dinheiro','rotulo':'AdSense'}], iw=420, em=[0,.4])
t0 = W('ali voce vai criar', 144); cena(t0, 'caderno', titulo='Conta no AdSense', itens=['1. Criar a conta','2. Código PIN','3. Forma de pagamento'], em=rel(t0, t0+.2, W('codigo',148), W('varias coisinhas',151)), marca='check')
t0 = W('nao vou especificar', 152); cena(t0, 'youtube', pagina='busca', busca='como configurar pagamento adsense', cps=24, itens=ADS, clica=0, emClique=7.0)
t0 = W('forma de pagamento', 164); cena(t0, 'fluxo', itens=[{'icone':'youtube','rotulo':'YouTube'},{'icone':'dinheiro','rotulo':'AdSense'},{'icone':'troca','rotulo':'Husky / Remessa'},{'icone':'real','rotulo':'Brasil'}], iw=320,
                                       em=rel(t0, t0+.2, W('adjacente',168), W('plataforma digital',170), W('converter',172)))
t0 = W('ganhar um dolar', 175); cena(t0, 'fluxo', itens=[{'icone':'dolar','rotulo':'Você ganha em dólar'},{'icone':'real','rotulo':'Recebe em real'}], iw=440, em=rel(t0, t0+.2, W('converte para',179)))
t0 = W('duas plataformas', 181); cena(t0, 'icones', titulo='Duas plataformas', tam=220, itens=[{'icone':HU,'rotulo':'Husky'},{'icone':RO,'rotulo':'Remessa Online'}], em=rel(t0, t0+.2, t0+.6))
t0 = W('eu estava usando', 190); cena(t0, 'numero', icone=RO, rotulo='Remessa Online', valor='7 meses', acima='eu usei por', abaixo='a taxa é um pouco mais alta')
t0 = W('a plataforma', 202); cena(t0, 'numero', icone=HU, rotulo='Husky', valor='1%', acima='taxa de conversão', abaixo='só isso')
t0 = W('primeiro pagamento', 208); cena(t0, 'numero', icone=HU, rotulo='Husky', valor='GRÁTIS', acima='o primeiro saque', abaixo='sai de graça', fx=[{'tipo':'dinheiro','t':1.0,'x':1300,'y':640,'n':10}])
t0 = W('remessa online', 213); cena(t0, 'ladoalado', titulo='Câmbio da Remessa Online', a={'icone':RO,'rotulo':'Valores menores','valor':'1,64%'}, b={'icone':RO,'rotulo':'Valores maiores','valor':'0,7%','cor':'verde'}, em=rel(t0, t0+.2, W('ate 0',218)-.2))
t0 = W('abaixo de', 226); cena(t0, 'ladoalado', titulo='Tarifa da Remessa Online', a={'rotulo':'Abaixo de R$ 1.200','valor':'R$ 39,90','cor':'acc'}, b={'rotulo':'Acima disso','valor':'R$ 0','cor':'verde','sub':'sem tarifa'}, meio='vs', em=rel(t0, t0+.15, W('acima disso',231)-.2))
t0 = W('iof', 232); cena(t0, 'numero', icone='banco', rotulo='Imposto', valor='IOF 0,38%', acima='e ainda entra')
t0 = W('resumindo', 236); cena(t0, 'compara', a={'icone':HU,'rotulo':'Husky','texto':'1% e o 1º saque grátis','tag':'melhor começando'}, b={'icone':RO,'rotulo':'Remessa Online','texto':'até 1,64% + R$ 39,90','tag':'mais caro'}, meio='vs', meioSub='canal começando')
t0 = W('valores grandes', 253); cena(t0, 'compara', a={'icone':HU,'rotulo':'Husky','texto':'1% de taxa'}, b={'icone':RO,'rotulo':'Remessa Online','texto':'até 0,7%','tag':'compensa mais'}, meio='vs', meioSub='quem já ganha muito')
t0 = W('precisam', 265); cena(t0, 'palavra', texto='O MELHOR PRA VOCÊ', tam=140, sub='veja o que compensa')
t0 = W('como o youtube paga', 270); cena(t0, 'titulo', rotulo='Pagamento', titulo='Como o YouTube paga')
t0 = W('fechamento', 276); cena(t0, 'fluxo', itens=[{'icone':'dolar','rotulo':'Mês 1: você ganha'},{'icone':'calendario','rotulo':'Dia 7 a 12: fechamento'},{'icone':'dinheiro','rotulo':'Saldo no AdSense'}], iw=400,
                                    em=rel(t0, t0+.2, W('7 a',279), W('saldo',285)))
t0 = W('a partir dai', 291); cena(t0, 'palavra', texto='O VALOR QUE CONTA', tam=140)
t0 = W('se voce ganhou', 295); cena(t0, 'calendario', mes='Janeiro', ano=2027, inicio=5, dias=31, marcas=[{'de':7,'ate':12,'t':r(W('janeiro',299), t0),'rotulo':'fecha o valor de dezembro'},{'de':21,'ate':26,'t':r(W('pagamento sai',301), t0),'rotulo':'pagamento'}],
     fx=[{'tipo':'dinheiro','t':r(W('pagamento sai',301), t0)+.9,'x':1250,'y':760,'n':10}])
t0 = W('lembrando', 305); cena(t0, 'numero', icone='dolar', rotulo='Mínimo para sacar', pre='US$ ', de=0, ate=100, dur=1.2, acima='mínimo', abaixo='por mês')
t0 = W('se voce tiver menos', 311); cena(t0, 'icones', itens=[{'icone':'dolar','rotulo':'US$ 73','selo':'x'},{'icone':'calendario','rotulo':'Fica para o mês seguinte'}], em=[.2,.8])
t0 = W('passar dessa meta', 318); cena(t0, 'ladoalado', a={'icone':'dolar','rotulo':'Abaixo da meta','valor':'US$ 73','sub':'não saca'}, b={'icone':'dolar','rotulo':'Passou da meta','valor':'US$ 100','cor':'verde','sub':'pode sacar'}, risca=True, em=[.1,.6], fx=[{'tipo':'dinheiro','t':1.1,'x':1400,'y':700,'n':10}])

# ---------------- OUTRAS FORMAS DE GANHAR (320–497 s) ----------------
t0 = W('outras formas', 320); cena(t0, 'icones', ent='orbe', titulo='Outras formas de ganhar', tam=200, itens=FORMAS, em=rel(t0, t0+.3, W('vender produtos',329), t0+.9, t0+1.2))
t0 = W('cta', 332); cena(t0, 'palavra', texto='CTA', tam=230, sub='no meio do vídeo, ele oferece um produto')
t0 = W('algum produto ou', 343); cena(t0, 'ytvideo', video='videos-usuario/disruptivo/camisetas-comprar.mp4', titulo='O que aconteceu com a marca de surfe dos anos 80?', canal='Seu canal', inscritos='98 mil inscritos', views=1.4, quando='há 3 semanas',
     desc=['A história completa da marca que dominou as praias.','Capítulos: 0:00 início • 4:12 a crise • 9:40 a volta','','🛒 Camiseta do canal: loja.seucanal.com','📸 Instagram: @seucanal'], destaque=3, emRolar=2.0, sugeridos=[VK[0],VK[1],VK[3]])
t0 = W('se voce vender', 351.1); cena(t0, 'ytcanal', canal='Seu canal', handle='seucanal', inscritos='98 mil inscritos', nvideos='87 vídeos', paleta=6, itens=VK[:4], viral={'i':0,'t':r(W('bate um',353.1), t0)-.4,'de':.03,'ate':1.0,'dur':1.4})
t0 = W('produto muito', 355.3); cena(t0, 'viewsgrana', video='videos-usuario/disruptivo/loja-roupas.mp4', titulo='O que aconteceu com a marca de surfe?', de=40000, ate=1000000, rpm=1.6, fxEm=[],
                                    fx=[{'tipo':'dinheiro','t':r(W('dobrar',358), t0)+.2,'x':1480,'y':430,'n':10}])
t0 = W('produto seu digital', 361); cena(t0, 'icones', titulo='O que vender', itens=[{'icone':'computador','rotulo':'Digital'},{'icone':'presente','rotulo':'Físico'},{'icone':'camisa','rotulo':'Roupa'},{'icone':'loja','rotulo':'Sapato'}], em=rel(t0, W('digital',362), W('fisico',364), W('roupa',367), W('sapato',368)))
t0 = W('voce consegue fazer', 370); cena(t0, 'palavra', texto='MESMO NICHO', tam=180, sub='a regra de ouro')
t0 = W('por exemplo', 376); cena(t0, 'icones', titulo='Combina', itens=[{'icone':'bola','rotulo':'Canal de futebol'},{'icone':'camisa','rotulo':'Camisas de time','selo':'ok','emSelo':r(W('vender bem',383), t0)}], em=rel(t0, W('futebol',378), W('camisas',381)))
t0 = W('agora se eu', 384); cena(t0, 'icones', titulo='Não combina', itens=[{'icone':'bola','rotulo':'Canal de futebol'},{'icone':'loja','rotulo':'Loja feminina','selo':'x','emSelo':r(W('nao faz',390), t0)}], em=rel(t0, t0+.2, W('loja feminina',386)))
t0 = W('tomar muito cuidado', 392); cena(t0, 'palavra', texto='CUIDADO', sub='com o nicho')
t0 = W('uma outra forma', 395); cena(t0, 'ytcanal', canal='Resenha Total', handle='resenhatotal', inscritos='215 mil inscritos', nvideos='312 vídeos', paleta=0,
     itens=VF[:4], emClique=r(W('requisito',403), t0)-.6, escolha=1, emEscolha=r(W('requisito',403), t0)+2.4,
     niveis=[{'nome':'Torcedor','preco':'R$ 2,00/mês','beneficios':['Selo de membro ao lado do nome','Emojis exclusivos']},{'nome':'Camisa 10','preco':'R$ 5,00/mês','beneficios':['Tudo do nível anterior','Vídeos só para membros','Lives exclusivas']}])
t0 = W('dinheiro ali todo', 407); cena(t0, 'icones', titulo='Dinheiro fixo', itens=[{'icone':'calendario','rotulo':'Todo mês'},{'icone':'equipe','rotulo':'Audiência fiel'}], em=rel(t0, t0+.2, W('audiencia',410)), fx=[{'tipo':'dinheiro','t':.5,'x':700,'y':620,'n':8}])
t0 = W('cobrar', 411); cena(t0, 'numeros', itens=[{'rotulo':'Membro','valor':'R$ 2'},{'rotulo':'Membro','valor':'R$ 3'},{'rotulo':'Membro','valor':'R$ 5'}], regua=False)
t0 = W('imagina', 416); cena(t0, 'numero', icone='coroa', rotulo='Membros', de=0, ate=10000, dur=1.4, acima='imagina', abaixo='pagando de R$ 2 a R$ 5 por mês', fx=[{'tipo':'dinheiro','t':1.6,'x':1300,'y':640,'n':9}])
t0 = W('vendo conteudos', 421); cena(t0, 'cartoes', imgs=[VK[0]['img'],VK[1]['img'],VK[3]['img']], cw=540, ch=304, legendas=['🔒 Só para membros','🔒 Só para membros','🔒 Só para membros'])
t0 = W('parcerias', 433); cena(t0, 'icones', ent='orbe', titulo='Mais uma forma', itens=[{'icone':'maos','rotulo':'Parcerias'},{'icone':'tendencia','rotulo':'Divulgações'}], em=rel(t0, t0+.2, W('divulgacoes',435)))
t0 = W('voce nao vai atras', 436); cena(t0, 'caderno', titulo='Elas chegam até você', itens=['• Proposta de parceria','• Divulgação no seu canal'], em=rel(t0, W('chegar',440)-1.2, W('chegar',440)+.6), destaque=0, emDestaque=r(W('chegar',440), t0)+2.2)
t0 = W('descricao', 443); cena(t0, 'palavra', texto='CONTATO', sub='na descrição do vídeo')
t0 = W('seja o', 449); cena(t0, 'ytvideo', video='videos-usuario/canetando/reporter-estadio.mp4', titulo='Como o técnico prendeu o craque num time que pode cair', canal='Seu canal', inscritos='215 mil inscritos', views=.84, quando='há 1 semana',
     desc=['Toda a história do contrato até 2034.','Capítulos: 0:00 o papel • 2:30 a cláusula • 6:10 o futuro','','💬 WhatsApp: (11) 9 0000-0000','📩 Parcerias e contato comercial: contato@seucanal.com'], destaque=4, emRolar=.9, emDestaque=r(W('deixar um',453), t0)+.2,
     sugeridos=[VF[1],VF[2],VF[3]])
t0 = W('a empresa', 459); cena(t0, 'fluxo', itens=[{'icone':'banco','rotulo':'Empresa'},{'icone':'email','rotulo':'Contato'},{'icone':'youtube','rotulo':'Seu canal'}], iw=380, em=rel(t0, t0+.2, W('entrar em contato',461), W('pelo seu canal',463)))
t0 = W('provavelmente', 464); cena(t0, 'cartoes', imgs=[VK[0]['img'],VF[0]['img'],VK[3]['img']], cw=540, ch=304, legendas=['1,4 mi de views','1,2 mi de views','1,1 mi de views'], fx=[{'tipo':'views','t':1.0,'de':800000,'ate':1400000,'x':960,'y':150,'fmt':'mi','dur':3.0}])
t0 = W('vai te mandar', 478); cena(t0, 'caderno', titulo='Proposta da empresa', itens=['Marca de chuteiras','1 vídeo por mês divulgando','Valor: a combinar'], em=rel(t0, t0+.3, W('proposta', 482), W('proposta', 482)+1.4), marca='check')
t0 = W('plano de um ano', 486); cena(t0, 'calendario', mes='Contrato', ano='1 ano', inicio=1, dias=12, marcas=[{'de':1,'ate':12,'t':.5,'rotulo':'parceria de 1 ano com a empresa'}])
t0 = W('essas sao', 492); cena(t0, 'icones', titulo='As formas de ganhar', tam=200, itens=FORMAS, em=rel(t0, t0+.2, t0+.5, t0+.8, t0+1.1))

# ---------------- FECHO (497–567 s) ----------------
t0 = W('imagina voce', 496); cena(t0, 'numero', icone='dinheiro', rotulo='Ganhar com todas', de=1, ate=4, dur=1.0, suf=' rendas', acima='imagina', fx=[{'tipo':'dinheiro','t':1.2,'x':1300,'y':640,'n':9}])
t0 = W('nao vai ganhar so', 501); cena(t0, 'icones', itens=[{'icone':'olho','rotulo':'Só visualizações','selo':'x'},{'icone':'dinheiro','rotulo':'Faturamento muito bom','selo':'ok','emSelo':r(W('muito bom',506), t0)}], em=[.1, r(W('muito bom',506), t0)-.5])
t0 = W('iludir', 508); cena(t0, 'palavra', texto='LONGO PRAZO', tam=180)
t0 = W('construcao', 511); cena(t0, 'fluxo', itens=[{'icone':'equipe','rotulo':'Audiência'},{'icone':'marca','rotulo':'Marca'},{'icone':'grafico','rotulo':'Resultado'}], iw=380, em=rel(t0, W('audiencia',512), W('marca',514), W('resultado',517)))
t0 = W('nao existe apenas', 519); cena(t0, 'palavra', texto='MAIS DE UMA FORMA', tam=140, sub='de ganhar dinheiro com o YouTube')
t0 = W('nas outras aulas', 524); cena(t0, 'caderno', titulo='Próximas aulas', itens=['Aula de monetização','Estrutura completa'], marca='check', em=rel(t0, W('aula especifica',527), W('estrutura',532)))
t0 = W('espero que', 536); cena(t0, 'palavra', texto='VALE MUITO A PENA', tam=140)
t0 = W('mudar a sua', 545); cena(t0, 'mesa3d', video='videos-usuario/canetando/gol-rede.mp4', titulo='O gol que ninguém esperava', canal='Seu canal', inscritos='215 mil inscritos', rotulo='isso muda vidas')
t0 = W('instagram', 557); cena(t0, 'icones', titulo='O digital dá essa possibilidade', itens=[{'icone':'camera','rotulo':'Instagram'},{'icone':'youtube','rotulo':'YouTube'},{'icone':'computador','rotulo':'Digital'}], em=rel(t0, t0+.2, W('youtube',558), W('digital',561)))
t0 = W('proxima aula', 564); cena(t0, 'titulo', ent='orbe', rotulo='Até a', titulo='Próxima aula', sub='como ganhar no YouTube')

# ---------------- cenas extras (ilustrar ao máximo) ----------------
t0 = W('vou focar', 48); cena(t0, 'palavra', texto='VISUALIZAÇÕES', tam=170, sub='o foco desta parte')
t0 = W('dobraram', 73); cena(t0, 'ladoalado', titulo='Horas assistidas', a={'icone':'relogio','rotulo':'Antes','valor':'4.000 h'}, b={'icone':'relogio','rotulo':'A partir de 2027','valor':'8.000 h','cor':'verde','sub':'o dobro'}, risca=True, em=[.1,.6])
t0 = W('bater as horas', 122); cena(t0, 'numero', icone='relogio', rotulo='Conteúdo bom', de=0, ate=4000, dur=1.0, suf=' h', acima='você bate', abaixo='bem rápido')
t0 = W('como configurar', 158.5); cena(t0, 'youtube', pagina='assistir', video=ADS[0], capa=ADS[0]['capa'], itens=ADS)
t0 = W('taxa dele', 196); cena(t0, 'compara', a={'icone':RO,'rotulo':'Remessa Online','texto':'taxa um pouco mais alta'}, b={'icone':HU,'rotulo':'Husky','texto':'taxa menor','tag':'mais barato'}, meio='vs')
t0 = W('conforme o valor que', 222.5); cena(t0, 'icones', titulo='Conforme o faturamento', itens=[{'icone':'grafico','rotulo':'Mais faturamento'},{'icone':RO,'rotulo':'Taxa menor'}], em=[.1,.6])
t0 = W('na remessa', 246.5); cena(t0, 'numero', icone=RO, rotulo='Remessa Online', valor='R$ 39,90', acima='tarifa fixa', abaixo='pesa nos valores pequenos')
t0 = W('chegando', 259); cena(t0, 'numero', icone=RO, rotulo='Remessa Online', valor='0,7%', acima='em volumes altos', abaixo='começa a compensar')
t0 = W('no comeco do mes', 281.5); cena(t0, 'palavra', texto='FECHAMENTO', tam=180, sub='o Google fecha as contas do mês anterior')
t0 = W('nao vou detalhar', 323.4); cena(t0, 'caderno', titulo='Vamos ver nas próximas aulas', itens=['Vender produtos','Seja membro','Parcerias'], marca='check', em=[.3,1.2,2.1])
t0 = W('e sobre vender', 328.3); cena(t0, 'titulo', ent='orbe', rotulo='Forma 02', titulo='Vender produtos')
t0 = W('falando no video', 337); cena(t0, 'mesa3d', video='videos-usuario/disruptivo/loja-roupas.mp4', titulo='A loja que virou febre', canal='Seu canal', inscritos='98 mil inscritos', rotulo='do nada ele oferece um produto')
t0 = W('entao tambem e uma forma bem', 427); cena(t0, 'icones', itens=[{'icone':'coroa','rotulo':'Membros'},{'icone':'dinheiro','rotulo':'Todo mês','selo':'ok'}], em=[.1,.5], fx=[{'tipo':'dinheiro','t':.9,'x':1250,'y':560,'n':8}])
t0 = W('porque voce ja tem', 476.5); cena(t0, 'numero', icone='inscritos', rotulo='Sua audiência', de=0, ate=215000, dur=1.0, acima='você já tem', abaixo='inscritos', cor='#22c55e')
t0 = W('muitas pessoas', 553); cena(t0, 'numero', icone='equipe', rotulo='Criadores', de=0, ate=1000000, dur=1.5, acima='muita gente', abaixo='já mudou de vida com o digital', cor='#22c55e')

C.sort(key=lambda c: c['t'])
for a, b in zip(C, C[1:]):
    if b['t'] - a['t'] < 1.4: print('AVISO cena curta', a['t'], a['tipo'], '→', b['t'], b['tipo'])
for c in C:
    if isinstance(c.get('em'), list): c['em'] = [max(0, x) for x in c['em']]
dur = round(PAL[-1]['e'] + 5, 2)
R = {'base': '../', 'cfg': {'trK':1.4}, 'audio': '../videos/aula-monetizacao/audio/narracao.mp3', 'duracao': dur, 'cenas': C,
     'som': {'trilhas': [{'t':0,'nome':'abertura','db':-15},{'t':W('bom para comecar',21),'nome':'aula','db':-30,'xf':3.0},{'t':W('proxima aula',564),'nome':'abertura','db':-12,'xf':1.0}],
             'cortes': [{'t':W('detalhe',57),'dur':.6},{'t':W('cta',332),'dur':.6}],
             'sfx': [{'t':round(W('dobrar',20)+.35,2),'nome':'contador','db':-20},{'t':round(W('100 dolares',309)+.3,2),'nome':'ding','db':-20}]}}
open(os.path.join(AQUI, '..', 'roteiro.js'), 'w').write('// Gerado por build/roteiro.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
ds = [b['t'] - a['t'] for a, b in zip(C, C[1:])]
print(f'{len(C)} cenas em {dur:.0f} s; média {sum(ds)/len(ds):.1f} s; maiores:', sorted([(round(d,1), C[i]['t'], C[i]['tipo']) for i, d in enumerate(ds)], reverse=True)[:8])
