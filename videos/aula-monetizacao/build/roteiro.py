"""Gera videos/aula-monetizacao/roteiro.js (edição grid2) a partir das palavras (palavras.json).
Cada cena fica ancorada numa palavra da fala; a peça entra ~0,4 s antes (LEAD). Peças g_* em cerebro-aula/grid2/LEIA-PRIMEIRO.md."""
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
    """ent padrão: chicote (TR2-01); a cada 3ª troca comum, corte seco (como a referência, que alterna chicote e corte)"""
    N[0] += 1
    if ent is None: ent = 'corte' if N[0] % 3 == 0 else 'chicote'
    k['t'] = t; k['tipo'] = tipo; k['ent'] = ent; C.append(k); return t
def rel(t0, *ts): return [round(t - t0, 2) for t in ts]
FORMAS = [{'icone':'olho','txt':'visualizações'},{'icone':'loja','txt':'vender produtos'},{'icone':'coroa','txt':'seja membro'},{'icone':'maos','txt':'parcerias'}]

# ---------------- GANCHO (0–22 s) ----------------
cena(0, 'viewsgrana', ent='corte', video='videos-usuario/canetando/gol-rede.mp4', titulo='O gol que ninguém esperava', de=12000, ate=1240000, rpm=1.1, fxEm=[],
     carimbo={'t':round(W('visualizacoes',3)+.2, 2),'txt':'o maior erro'}, fx=[{'tipo':'dinheiro','t':1.2,'x':1480,'y':430,'n':7},{'tipo':'dinheiro','t':2.9,'x':1480,'y':430,'n':7}])
t0 = W('nessa aula', 5); cena(t0, 'g_tag', rotulo='o maior erro de quem começa', pre='Ganhar só com', itens=['visualizações'], risca=round(W('somente')-t0, 2), novo='mais de uma renda', emNovo=round(W('somente')-t0+.6, 2))
t0 = W('ensinar', 11); cena(t0, 'g_caixas', rotulo='nesta aula', itens=FORMAS, em=rel(t0, t0+.4, t0+.9, t0+1.4, t0+1.9))
t0 = W('lucrar', 16); cena(t0, 'g_numero', rotulo='seu faturamento', de=1, ate=2, sufixo='×', em=round(W('dobrar',20)-t0, 2), dur=.8, sub='vai dobrar', tam=280)

# ---------------- VISUALIZAÇÕES E REQUISITOS (22–136 s) ----------------
t0 = W('bom para comecar', 21); cena(t0, 'youtube', pagina='inicio', itens=VF, escolha=0, emEscolha=round(W('como vocês',25)-t0+.6, 2), etiqueta='YOUTUBE')
t0 = W('canal novo', 28); cena(t0, 'g_trilha', rotulo='canal novo', itens=['canal novo','requisitos','monetização'], em=rel(t0, t0+.3, W('requisitos',33), W('youtube entrega',36)))
t0 = W('focar', 37); cena(t0, 'g_icones', rotulo='formas de ganhar no youtube', itens=[{'icone':'olho','nome':'visualizações'},{'icone':'usuario','nome':'fãs'},{'icone':'loja','nome':'produtos'}],
                       em=rel(t0, t0+.2, W('fas',41), W('vendendo',46)), destaque=0, emDestaque=round(W('vou focar',48)-t0, 2), apaga=round(W('vou focar',48)-t0+.3, 2), pilulaDestaque='foco desta parte')
t0 = W('monetizar do youtube', 50); cena(t0, 'ytstudio', canal='Seu canal', etiqueta='PAINEL DO YOUTUBE STUDIO',
     itens=[{'rotulo':'Inscritos','atual':1000,'meta':1000,'unid':'inscritos'},{'rotulo':'Horas de exibição públicas (12 meses)','atual':4000,'meta':4000,'unid':'horas assistidas'}],
     em=rel(t0, W('mil inscritos',51), W('4 mil horas',54)))
t0 = W('detalhe', 57); cena(t0, 'g_frase', txt='um detalhe <span class="g2-lima">muito importante</span>', tam=120)
t0 = W('a partir do dia', 60); cena(t0, 'calendario', mes='Fevereiro', ano=2027, inicio=1, dias=28, marcas=[{'dia':1,'t':round(W('fevereiro',61)-t0+.3, 2),'rotulo':'requisitos mudam','circulo':True}])
t0 = W('bater mil', 67); cena(t0, 'ytstudio', canal='Seu canal', itens=[{'rotulo':'Inscritos','atual':1000,'meta':1000,'unid':'inscritos'},{'rotulo':'Horas de exibição públicas (12 meses)','de':4000,'atual':4000,'meta':4000,'unid':'horas assistidas','muda':{'t':round(W('8 mil',69)-t0, 2),'meta':8000}}],
     em=[.1,.2], aviso={'t':round(W('dobraram',73)-t0, 2),'txt':'A partir de 1º de fevereiro de 2027: 8.000 horas (o dobro)'}, foco=[{'t':.2,'x':1120,'y':560,'s':1.25}])
t0 = W('shorts', 77); cena(t0, 'g_lista', titulo='Shorts', itens=[{'txt':'1.000 inscritos'},{'txt':'20 milhões de visualizações'}], em=rel(t0, W('mil seguidores',81), W('20 milhoes',83)))
t0 = W('antes era', 86); cena(t0, 'g_numero', rotulo='views em shorts', de=10, ate=20, sufixo=' milhões', em=round(W('20 milhoes',88)-t0, 2), dur=.9, sub='antes eram 10 milhões', tam=200, emSub=.3)
t0 = W('assustado', 91); cena(t0, 'g_frase', txt='parece <span class="g2-lima">muito</span>?', tam=150, sub='não é tão difícil', emSub=round(W('nao e uma coisa',96)-t0, 2))
t0 = W('dois videos', 98); cena(t0, 'g_capas', rotulo='dois vídeos', capas=[{'img':VF[0]['img'],'titulo':VF[0]['titulo'],'views':'100 mil views'},{'img':VF[1]['img'],'titulo':VF[1]['titulo'],'views':'100 mil views'}], em=rel(t0, t0+.1, t0+.4), cw=620)
t0 = W('ou que seja', 101); cena(t0, 'g_capas', rotulo='ou vários vídeos somando', capas=[{'img':VK[0]['img'],'titulo':VK[0]['titulo'],'views':'30 mil views'},{'img':VK[3]['img'],'titulo':VK[3]['titulo'],'views':'50 mil views'},{'img':VK[1]['img'],'titulo':VK[1]['titulo'],'views':'30 mil views'}],
                                em=rel(t0, W('bate 30',102), W('outro bate 50',103), W('outro bate 30',104)))
t0 = W('contabilizar', 106); cena(t0, 'mesa3d', video='videos-usuario/canetando/pai-e-jogador.mp4', titulo='Como o técnico prendeu o craque num time que pode cair', canal='Seu canal', inscritos='215 mil inscritos',
     capas=[VF[0]['img'],VF[1]['img'],VF[2]['img'],VF[4]['img']], rotulo='assistindo até o final', emZoom=2.6)
t0 = W('isso e o que', 112); cena(t0, 'g_numero', rotulo='horas assistidas', de=0, ate=4000, sufixo=' h', em=.3, dur=2.2, sub='bate rapidinho', emSub=round(W('rapidinho',116)-t0, 2))
t0 = W('tudo depende', 117); cena(t0, 'g_icones', rotulo='depende do seu conteúdo', itens=[{'icone':'ok','nome':'bom'},{'icone':'x','nome':'ruim'}], em=rel(t0, W('se ele e bom',119), W('ruim',120)), destaque=0, emDestaque=round(W('bater as horas',122)-t0, 2), pilulaDestaque='bate as horas rápido')
t0 = W('duracao', 125); cena(t0, 'g_icones', rotulo='e da duração do vídeo', itens=[{'icone':'relogio','nome':'1 hora'},{'icone':'tempo','nome':'40 minutos'},{'icone':'filme','nome':'documentário'}], em=rel(t0, W('uma hora',129), W('40 minutos',130), W('documentario',131)))
t0 = W('bem mais rapido', 134); cena(t0, 'g_frase', rotulo='horas assistidas', txt='bem mais <span class="g2-lima">rápido</span>', tam=140, barra={'de':0,'ate':1,'em':.2,'dur':1.0})

# ---------------- RECEBER O DINHEIRO (136–320 s) ----------------
t0 = W('sacando', 137); cena(t0, 'g_icones', ent='chicote', rotulo='para sacar o dinheiro', liga=True, itens=[{'icone':'youtube','nome':'YouTube'},{'icone':'dinheiro','nome':'AdSense'}], em=rel(t0, t0+.2, W('conta no',143)))
t0 = W('ali voce vai criar', 144); cena(t0, 'caderno', titulo='Conta no AdSense', itens=['1. Criar a conta','2. Código PIN','3. Forma de pagamento'], em=rel(t0, t0+.2, W('codigo',148), W('varias coisinhas',151)), marca='check')
t0 = W('nao vou especificar', 152); cena(t0, 'youtube', pagina='busca', busca='como configurar pagamento adsense', cps=24, itens=ADS, etiqueta='PESQUISE NO YOUTUBE')
t0 = W('forma de pagamento', 164); cena(t0, 'g_icones', rotulo='o caminho do dinheiro', liga=True, itens=[{'icone':'youtube','nome':'YouTube'},{'icone':'dinheiro','nome':'AdSense'},{'icone':'troca','nome':'Husky / Remessa'},{'icone':'real','nome':'Brasil'}],
                                       em=rel(t0, t0+.2, W('adjacente',168), W('plataforma digital',170), W('converter',172)))
t0 = W('ganhar um dolar', 175); cena(t0, 'g_icones', rotulo='você ganha em dólar', liga=True, itens=[{'icone':'dolar','nome':'dólar'},{'icone':'real','nome':'real'}], em=rel(t0, t0+.2, W('converte para',179)))
t0 = W('duas plataformas', 181); cena(t0, 'g_icones', rotulo='duas plataformas', itens=[{'icone':'img:logos/husky.png','pilula':'01','nome':'Husky'},{'icone':'logo:logos/remessa-online.png','pilula':'02','nome':'Remessa Online'}], em=rel(t0, W('creatos',183), W('remessa',188)))
t0 = W('eu estava usando', 190); cena(t0, 'g_numero', rotulo='usei a remessa online por', de=0, ate=7, sufixo=' meses', em=round(W('7 meses',193)-t0, 2), dur=.8, sub='a taxa é um pouco mais alta', emSub=round(W('taxa dele',196)-t0, 2), tam=220)
t0 = W('a plataforma', 202); cena(t0, 'g_anel', rotulo='husky · taxa de conversão', pct=1, dec=0, em=round(W('cobra',204)+.5-t0, 2), dur=1.0, sub='husky')
t0 = W('primeiro pagamento', 208); cena(t0, 'g_cartao', rotulo='husky', titulo='primeiro saque', icone='img:logos/husky.png', valor='grátis', sub='sai de graça', lima=True, fx=[{'tipo':'dinheiro','t':1.0,'x':960,'y':640,'n':10}])
t0 = W('remessa online', 213); cena(t0, 'g_numero', rotulo='remessa online · câmbio', de=1.64, ate=.7, dec=2, sufixo='%', prefixo='', em=round(W('ate 0',218)-t0, 2), dur=1.2, sub='conforme o valor', emSub=round(W('conforme',221)-t0, 2))
t0 = W('abaixo de', 226); cena(t0, 'g_cartao', rotulo='remessa online · tarifa por saque', itens=[{'titulo':'abaixo de R$ 1.200','icone':'real','valor':'R$ 39,90','sub':'tarifa fixa'},{'titulo':'acima disso','icone':'real','valor':'R$ 0','sub':'sem tarifa','lima':True}], em=rel(t0, t0+.1, W('acima',230)), tam=96)
t0 = W('iof', 232); cena(t0, 'g_cartao', rotulo='e ainda entra', titulo='imposto', icone='banco', valor='IOF 0,38%')
t0 = W('resumindo', 236); cena(t0, 'g_compara', ent='chicote', rotulo='canal começando · saque abaixo de R$ 1.200', a={'nome':'Husky','icone':'img:logos/husky.png'}, b={'nome':'Remessa Online','icone':'logo:logos/remessa-online.png'},
                               linhas=[{'rot':'taxa','a':'1%','b':'0,7% a 1,64%','melhor':'a'},{'rot':'1º saque','a':'grátis','b':'pago','melhor':'a'},{'rot':'tarifa fixa','a':'sem tarifa','b':'R$ 39,90','melhor':'a'}],
                               em=rel(t0, W('valores pequenos',238), W('mais barato',245), W('tarifa ela',247)))
t0 = W('valores grandes', 253); cena(t0, 'g_compara', rotulo='quem já ganha muito', a={'nome':'Husky','icone':'img:logos/husky.png'}, b={'nome':'Remessa Online','icone':'logo:logos/remessa-online.png'},
                                     linhas=[{'rot':'taxa','a':'1%','b':'até 0,7%','melhor':'b'},{'rot':'volumes altos','a':'—','b':'compensa mais','melhor':'b'}], em=rel(t0, W('menos de 1',257), W('compensar',263)))
t0 = W('precisam', 265); cena(t0, 'g_frase', txt='veja o que é <span class="g2-lima">melhor pra você</span>', tam=110)
t0 = W('como o youtube paga', 270); cena(t0, 'g_icones', ent='chicote', rotulo='como o youtube paga', itens=[{'icone':'calendario','nome':'o calendário do pagamento'}], tam=240, em=[.2])
t0 = W('a partir dai', 291); cena(t0, 'g_frase', txt='esse é o valor <span class="g2-lima">que conta</span>', tam=130)
t0 = W('fechamento', 276); cena(t0, 'g_linha', rotulo='todo mês', pontos=[{'data':'mês 1','txt':'você ganha','icone':'dolar'},{'data':'dia 7 a 12','txt':'fechamento das contas','icone':'calendario'},{'data':'saldo','txt':'entra no AdSense','icone':'dinheiro'}],
                                    em=rel(t0, t0+.2, W('7 a',279), W('saldo',285)))
t0 = W('se voce ganhou', 295); cena(t0, 'calendario', mes='Janeiro', ano=2027, inicio=5, dias=31, marcas=[{'de':7,'ate':12,'t':round(W('janeiro',299)-t0, 2),'rotulo':'fecha o valor de dezembro'},{'de':21,'ate':26,'t':round(W('pagamento sai',301)-t0, 2),'rotulo':'pagamento'}],
     fx=[{'tipo':'dinheiro','t':round(W('pagamento sai',301)-t0+.9, 2),'x':1250,'y':760,'n':10}])
t0 = W('lembrando', 305); cena(t0, 'g_anel', rotulo='mínimo para sacar', pct=100, prefixo='US$ ', sufixo='', em=round(W('100 dolares',309)-t0, 2), dur=1.2, sub='por mês')
t0 = W('se voce tiver menos', 311); cena(t0, 'g_anel', rotulo='abaixo de us$ 100', pct=73, prefixo='US$ ', sufixo='', em=.3, dur=1.1, sub='não saca no mês', tamNum=110)
t0 = W('passar dessa meta', 318); cena(t0, 'g_frase', txt='passe da meta de <span class="g2-lima">US$ 100</span>', tam=110, barra={'de':.73,'ate':1,'em':.3,'dur':.9}, fx=[{'tipo':'dinheiro','t':1.25,'x':960,'y':700,'n':10}])

# ---------------- OUTRAS FORMAS DE GANHAR (320–497 s) ----------------
t0 = W('outras formas', 320); cena(t0, 'g_caixas', ent='chicote', rotulo='outras formas de ganhar', itens=FORMAS, em=rel(t0, t0+.3, W('vender produtos',329), t0+99, t0+99))
t0 = W('cta', 332); cena(t0, 'g_frase', rotulo='chamada para ação', txt='CTA', tam=230, sub='no meio do vídeo, ele oferece um produto', emSub=round(W('do nada',340)-t0, 2))
t0 = W('algum produto ou', 343); cena(t0, 'ytvideo', video='videos-usuario/disruptivo/camisetas-comprar.mp4', titulo='O que aconteceu com a marca de surfe dos anos 80?', canal='Seu canal', inscritos='98 mil inscritos', views=1.4, quando='há 3 semanas',
     desc=['A história completa da marca que dominou as praias.','Capítulos: 0:00 início • 4:12 a crise • 9:40 a volta','','🛒 Camiseta do canal: loja.seucanal.com','📸 Instagram: @seucanal'], destaque=3, emRolar=2.0,
     sugeridos=[VK[0],VK[1],VK[3]], etiqueta='LINK NA DESCRIÇÃO')
t0 = W('se o seu video', 351); cena(t0, 'g_numero', rotulo='views do vídeo', de=0, ate=1000000, em=round(W('um milhao',353)-t0, 2), dur=1.0, sub='+ um produto bom = faturamento dobra', emSub=round(W('dobrar',358)-t0, 2), tam=200, fx=[{'tipo':'dinheiro','t':round(W('dobrar',358)-t0+.2, 2),'x':960,'y':760,'n':10}])
t0 = W('produto seu digital', 361); cena(t0, 'g_icones', rotulo='o que vender', itens=[{'icone':'computador','nome':'digital'},{'icone':'presente','nome':'físico'},{'icone':'camisa','nome':'roupa'},{'icone':'loja','nome':'sapato'}], em=rel(t0, W('digital',362), W('fisico',364), W('roupa',367), W('sapato',368)))
t0 = W('voce consegue fazer', 370); cena(t0, 'g_frase', rotulo='regra de ouro', txt='do <span class="g2-lima">mesmo nicho</span>', tam=150)
t0 = W('por exemplo', 376); cena(t0, 'g_icones', rotulo='combina', liga=True, itens=[{'icone':'bola','nome':'canal de futebol'},{'icone':'camisa','nome':'camisas de time'}], em=rel(t0, W('futebol',378), W('camisas',381)), frase={'txt':'vende bem','em':round(W('vender bem',383)-t0, 2)})
t0 = W('tomar muito cuidado', 392); cena(t0, 'g_frase', txt='cuidado com <span class="g2-lima">o nicho</span>', tam=140)
t0 = W('agora se eu', 384); cena(t0, 'g_icones', rotulo='não combina', liga=True, itens=[{'icone':'bola','nome':'canal de futebol'},{'icone':'loja','nome':'loja feminina'}], em=rel(t0, t0+.2, W('loja feminina',386)), frase={'txt':'não faz sentido','em':round(W('nao faz',390)-t0, 2),'cor':'#e5484d'})
t0 = W('uma outra forma', 395); cena(t0, 'ytcanal', ent='chicote', canal='Resenha Total', handle='resenhatotal', inscritos='215 mil inscritos', nvideos='312 vídeos', slogan='vídeo novo toda semana', paleta=0,
     itens=[{'titulo':'O drible que parou o estádio','views':1.2,'quando':'há 1 semana','capa':{'estilo':'campo','txt':'O drible<br>impossível'}},{'titulo':'A virada mais louca do ano','views':.84,'quando':'há 2 semanas','capa':{'estilo':'noite','txt':'Virada<br>histórica','seta':True}},
            {'titulo':'5 jogadores que sumiram','views':.52,'quando':'há 3 semanas','capa':{'estilo':'vermelho','num':'5','txt':'Sumiram<br>do mapa'}},{'titulo':'Os gols mais bonitos','views':2.1,'quando':'há 1 mês','capa':{'estilo':'laranja','num':'TOP 10','txt':'Golaços'}}], emClique=round(W('requisito',403)-t0-.6, 2), escolha=1, emEscolha=round(W('requisito',403)-t0+2.4, 2),
     niveis=[{'nome':'Torcedor','preco':'R$ 2,00/mês','beneficios':['Selo de membro ao lado do nome','Emojis exclusivos']},{'nome':'Camisa 10','preco':'R$ 5,00/mês','beneficios':['Tudo do nível anterior','Vídeos só para membros','Lives exclusivas']}])
t0 = W('dinheiro ali todo', 407); cena(t0, 'g_icones', rotulo='dinheiro fixo', itens=[{'icone':'calendario','nome':'todo mês'},{'icone':'equipe','nome':'audiência fiel'}], em=rel(t0, t0+.2, W('audiencia',410)), fx=[{'tipo':'dinheiro','t':.5,'x':700,'y':620,'n':8}])
t0 = W('cobrar', 411); cena(t0, 'g_cartao', rotulo='por mês', itens=[{'titulo':'membro','icone':'coroa','valor':'R$ 2'},{'titulo':'membro','icone':'coroa','valor':'R$ 3'},{'titulo':'membro','icone':'coroa','valor':'R$ 5','lima':True}],
                                 em=rel(t0, W('dois',413), W('tres',413.5), W('cinco',414)), w=420, h=260, tam=96)
t0 = W('imagina', 416); cena(t0, 'g_numero', rotulo='imagina', de=0, ate=10000, sufixo=' membros', em=round(W('dez mil',418)-t0, 2), dur=1.0, sub='pagando de R$ 2 a R$ 5 por mês', emSub=round(W('pagando',420)-t0, 2), tam=190)
t0 = W('vendo conteudos', 421); cena(t0, 'g_icones', rotulo='para os membros', itens=[{'icone':'cadeado','nome':'conteúdo exclusivo'}], tam=240, destaque=0, emDestaque=round(W('exclusivos',426)-t0, 2), pilulaDestaque='só para eles', em=[.2])
t0 = W('parcerias', 433); cena(t0, 'g_icones', ent='chicote', rotulo='mais uma forma', liga=True, itens=[{'icone':'maos','nome':'parcerias'},{'icone':'tendencia','nome':'divulgações'}], em=rel(t0, t0+.2, W('divulgacoes',435)))
t0 = W('voce nao vai atras', 436); cena(t0, 'caderno', titulo='Elas chegam até você', itens=['• Proposta de parceria','• Divulgação no seu canal'], em=rel(t0, W('chegar',440)-1.2, W('chegar',440)+.6), destaque=0, emDestaque=round(W('chegar',440)-t0+2.2, 2))
t0 = W('descricao', 443); cena(t0, 'g_frase', txt='deixe um <span class="g2-lima">contato</span>', tam=150, sub='na descrição do vídeo', emSub=round(W('descricao',443)-t0+.5, 2))
t0 = W('seja o', 449); cena(t0, 'ytvideo', video='videos-usuario/canetando/reporter-estadio.mp4', titulo='Como o técnico prendeu o craque num time que pode cair', canal='Seu canal', inscritos='215 mil inscritos', views=.84, quando='há 1 semana',
     desc=['Toda a história do contrato até 2034.','Capítulos: 0:00 o papel • 2:30 a cláusula • 6:10 o futuro','','💬 WhatsApp: (11) 9 0000-0000','📩 Parcerias e contato comercial: contato@seucanal.com'], destaque=4, emRolar=.9, emDestaque=round(W('deixar um',453)-t0+.2, 2),
     sugeridos=[VF[1],VF[2],VF[3]], etiqueta='CONTATO NA DESCRIÇÃO')
t0 = W('a empresa', 459); cena(t0, 'g_icones', rotulo='a empresa procura você', liga=True, itens=[{'icone':'banco','nome':'empresa'},{'icone':'email','nome':'contato'},{'icone':'youtube','nome':'seu canal'}], em=rel(t0, t0+.2, W('entrar em contato',461), W('pelo seu canal',463)))
t0 = W('canal ele ta grande', 469); cena(t0, 'g_capas', rotulo='canal grande, boas visualizações', capas=[{'img':VK[0]['img'],'titulo':VK[0]['titulo'],'views':'1,4 mi de views'},{'img':VF[0]['img'],'titulo':VF[0]['titulo'],'views':'1,2 mi de views'},{'img':VK[3]['img'],'titulo':VK[3]['titulo'],'views':'1,1 mi de views'}],
                                             em=rel(t0, t0+.1, t0+.3, t0+.5), destaque=None, fx=[{'tipo':'views','t':1.0,'de':800000,'ate':1400000,'x':960,'y':150,'fmt':'mi','dur':3.0}])
t0 = W('vai te mandar', 478); cena(t0, 'g_trilha', rotulo='a parceria', itens=['mensagem','proposta','fechou'], em=rel(t0, t0+.2, W('proposta',482), W('fechar um',485)))
t0 = W('plano de um ano', 486); cena(t0, 'g_cartao', rotulo='parceria', titulo='contrato', icone='calendario', valor='1 ano', sub='com uma empresa', lima=True)
t0 = W('essas sao', 492); cena(t0, 'g_caixas', ent='chicote', rotulo='as formas de ganhar', itens=FORMAS, em=rel(t0, t0+.2, t0+.5, t0+.8, t0+1.1))

# ---------------- FECHO (497–567 s) ----------------
t0 = W('imagina voce', 496); cena(t0, 'g_numero', rotulo='ganhar com todos', de=1, ate=4, sufixo=' rendas', em=.6, dur=1.0, tam=220)
t0 = W('nao vai ganhar so', 501); cena(t0, 'g_tag', pre='Só com', itens=['visualizações'], risca=round(W('visualizacoes',503)-t0+.3, 2), novo='faturamento muito bom', emNovo=round(W('muito bom',506)-t0, 2))
t0 = W('iludir', 508); cena(t0, 'g_frase', txt='é <span class="g2-lima">longo prazo</span>', tam=160, barra={'de':0,'ate':1,'em':.4,'dur':3.0})
t0 = W('construcao', 511); cena(t0, 'g_trilha', rotulo='construção', itens=['audiência','marca','resultado'], em=rel(t0, W('audiencia',512), W('marca',514), W('resultado',517)))
t0 = W('nao existe apenas', 519); cena(t0, 'g_frase', txt='mais de <span class="g2-lima">uma</span> forma', tam=160, sub='de ganhar dinheiro com o YouTube', emSub=1.6)
t0 = W('nas outras aulas', 524); cena(t0, 'g_icones', rotulo='próximas aulas', itens=[{'icone':'livro','nome':'aula de monetização'},{'icone':'engrenagem','nome':'estrutura completa'}], em=rel(t0, W('aula especifica',527), W('estrutura',532)))
t0 = W('espero que', 536); cena(t0, 'g_frase', txt='vale <span class="g2-lima">muito</span> a pena', tam=150)
t0 = W('mudar a sua', 545); cena(t0, 'g_frase', txt='isso <span class="g2-lima">muda vidas</span>', tam=160)
t0 = W('instagram', 557); cena(t0, 'g_icones', ent='chicote', rotulo='o digital dá essa possibilidade', itens=[{'icone':'camera','nome':'Instagram'},{'icone':'youtube','nome':'YouTube'},{'icone':'computador','nome':'digital'}], em=rel(t0, t0+.2, W('youtube',558), W('digital',561)))
t0 = W('proxima aula', 564); cena(t0, 'g_fim', ent='chicote', rotulo='assista à próxima aula', faixa1='ATÉ A PRÓXIMA', faixa2='AULA')

C.sort(key=lambda c: c['t'])
for a, b in zip(C, C[1:]):
    if b['t'] - a['t'] < 1.5: print('AVISO cena curta', a['t'], a['tipo'], '→', b['t'], b['tipo'])
for c in C:
    if isinstance(c.get('em'), list): c['em'] = [max(0, x) for x in c['em']]
dur = round(PAL[-1]['e'] + 7, 2)   # 7 s de tela final só com música, como a referência
t_tec, t_volta = W('sacando', 137), W('outras formas', 320)
R = {'base': '../', 'edicao': 'grid2', 'audio': '../videos/aula-monetizacao/audio/narracao.mp3', 'duracao': dur, 'cenas': C,
     'som': {'trilhas': [{'t':0,'nome':'animada','db':-15},{'t':W('bom para comecar',21),'nome':'aula','db':-30,'xf':3.0},{'t':round(PAL[-1]['e']+.3,2),'nome':'animada','db':-9,'xf':1.5}],
             'cortes': [{'t':W('detalhe',57),'dur':.9},{'t':W('cta',332),'dur':.8}],
             'sfx': [{'t':round(W('dobrar',20)+.35,2),'nome':'contador','db':-20},{'t':round(W('100 dolares',309)+.3,2),'nome':'ding','db':-20}]}}
open(os.path.join(AQUI, '..', 'roteiro.js'), 'w').write('// Gerado por build/roteiro.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
ds = [b['t'] - a['t'] for a, b in zip(C, C[1:])]
print(f'{len(C)} cenas em {dur:.0f} s; média {sum(ds)/len(ds):.1f} s; maiores:', sorted([(round(d,1), C[i]['t'], C[i]['tipo']) for i, d in enumerate(ds)], reverse=True)[:8])
print('chicotes:', sum(c['ent']=='chicote' for c in C), 'cortes:', sum(c['ent']=='corte' for c in C))
