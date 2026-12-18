"""Gera videos/aula-claude/roteiro.js a partir das palavras (palavras.json): cada cena ancorada numa palavra da fala."""
import json, os, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
PAL = json.load(open(os.path.join(AQUI, 'palavras.json')))
norm = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn').strip('.,!?;:')
LEAD = .4
def W(palavra, depois=0.0, lead=LEAD, _tent=0):
    """início da primeira ocorrência da palavra (ou frase) depois do tempo dado, menos a antecipação"""
    alvo = [norm(p) for p in palavra.split()]
    for i, p in enumerate(PAL):
        if p['s'] < depois: continue
        if all(i + k < len(PAL) and norm(PAL[i + k]['w']).startswith(a) for k, a in enumerate(alvo)):
            return round(max(0, p['s'] - lead), 2)
    if _tent < 3:
        return W(palavra, depois - 4, lead, _tent + 1)
    raise ValueError(f'palavra não encontrada: {palavra} depois de {depois}')
Q = lambda n: f'projetos/quadros/{n}.jpg'
C = []
def cena(t, tipo, **k):
    k['t'] = t; k['tipo'] = tipo; C.append(k); return t
def rel(t0, *ts): return [round(t - t0, 2) for t in ts]

# ---------------- ABERTURA ----------------
t = cena(0, 'titulo', rotulo='Aula 01', titulo='Criar conteúdo com IA', sub='por que ficou tão fácil')
t = cena(W('facilidade'), 'icones', ent='zoom', titulo='Criar conteúdo hoje', itens=[{'icone':'filme','rotulo':'Vídeo'},{'icone':'imagem','rotulo':'Capa'},{'icone':'onda','rotulo':'Narração'}])
t = cena(W('inteligencia', 9), 'logo', ent='zoom', icone='cerebro', nome='Inteligência artificial', sub='nas suas mãos')
t0 = W('mais rapido', 12); cena(t0, 'icones', ent='subir', itens=[{'icone':'raio','rotulo':'Mais rápido'},{'icone':'dinheiro','rotulo':'Mais barato'}], em=rel(t0, t0+.1, W('economizar', 13)))
# ---------------- HÁ 5 ANOS ----------------
t = cena(W('5', 16), 'numero', ent='lado', valor='5 anos', acima='há', abaixo='atrás')
t = cena(W('youtube', 20), 'logo', ent='zoom', icone='youtube', nome='Vídeo para o YouTube')
t = cena(W('3d', 23), 'cartoes', ent='subir', modo='leque', imgs=[Q('urso-soldado_2'),Q('taxis-do-marne_2'),Q('urso-soldado_4')], legendas=['3D','2D','Efeitos dinâmicos'])
t = cena(W('dinheiro', 30), 'logo', ent='zoom', icone='dinheiro', nome='Muito dinheiro')
t0 = W('equipamento', 33); cena(t0, 'icones', ent='subir', titulo='Equipamento', itens=[{'icone':'camera','rotulo':'Câmera'},{'icone':'mic','rotulo':'Microfone'},{'icone':'computador','rotulo':'Computador'}], em=rel(t0, W('camera',33)+.1, W('microfone',33), W('computador',34)))
t0 = W('editor', 36); cena(t0, 'icones', ent='lado', titulo='Equipe', itens=[{'icone':'editor','rotulo':'Editor'},{'icone':'marca','rotulo':'Designer'},{'icone':'roteiro','rotulo':'Roteirista'}], em=rel(t0, t0+.1, W('design',37), W('roteirista',38)))
t = cena(W('estrutura', 40), 'palavra', ent='orbe', texto='ESTRUTURA', sub='muito grande e cara')
t = cena(W('youtubers', 44), 'logo', ent='zoom', icone='youtube', vidro=True, nome='Relatos de youtubers')
t0 = W('10', 47); cena(t0, 'numero', ent='subir', valor='R$ 10 mil', troca=[{'em':round(W('15',47)-t0,2),'valor':'R$ 15 mil'}], acima='até', abaixo='por vídeo elaborado')
# ---------------- HOJE (virada) ----------------
t = cena(W('hoje', 52), 'compara', ent='feixe', a={'icone':'equipe','rotulo':'Antes','texto':'Equipe inteira','tag':'R$ 15 mil'}, b={'icone':'cerebro','rotulo':'Hoje','texto':'Inteligência artificial','tag':'rápido e barato'}, meio='→')
t0 = W('sem gastar', 55); cena(t0, 'icones', ent='subir', itens=[{'icone':'raio','rotulo':'Mais rápido'},{'icone':'dinheiro','rotulo':'Sem gastar muito'}], em=rel(t0, W('mais rapido',53), t0+.1))
t0 = W('plano', 62); cena(t0, 'icones', ent='subir', itens=[{'icone':'celular','rotulo':'Aplicativo de IA'},{'icone':'dinheiro','rotulo':'Plano mensal'}], em=rel(t0, t0+.1, W('aplicativo',63)))
t = cena(W('principal', 68), 'logo', ent='orbe', icone='claude', nome='Claude', sub='o principal aplicativo')
t = cena(W('funcionario', 72), 'compara', ent='zoom', a={'icone':'usuario','rotulo':'','texto':'Um funcionário seu'}, b={'icone':'claude','rotulo':'','texto':'Claude'}, meio='=')
t0 = W('tudo pra voce', 75); cena(t0, 'checklist', ent='subir', titulo='Ele faz por você', itens=['Pesquisa','Roteiro','Edição','Capa'])
t = cena(W('curso', 78), 'titulo', ent='zoom', rotulo='Ao longo do curso', titulo='O que ele faz', sub='e o que ele não faz')
t = cena(W('consegue fazer tudo', 83), 'palavra', ent='zoom', texto='TUDO')
t0 = W('criador', 87); cena(t0, 'icones', ent='subir', itens=[{'icone':'usuario','rotulo':'Criador de conteúdo'},{'icone':'camera','rotulo':'Mostrar o rosto','selo':'x'}], em=rel(t0, t0+.1, W('rosto',89)-.3))
t = cena(W('mais facil', 92), 'palavra', ent='zoom', texto='MAIS FÁCIL')
# ---------------- MEU EXEMPLO ----------------
t = cena(W('exemplo', 93), 'titulo', ent='feixe', rotulo='Exemplo real', titulo='Como eu criava')
t = cena(W('marketing', 98), 'numero', ent='subir', icone='grafico', rotulo='Marketing digital', valor='+6 anos', abaixo='criando conteúdo')
t = cena(W('diferenca', 105), 'palavra', ent='zoom', texto='DIFERENÇA', sub='muito grande')
t0 = W('tempo', 108); cena(t0, 'icones', ent='subir', itens=[{'icone':'relogio','rotulo':'Mais tempo'},{'icone':'alvo','rotulo':'Foco em outras coisas'},{'icone':'dinheiro','rotulo':'Mais dinheiro'}], em=rel(t0, t0+.1, W('focar',111), W('dinheiro',114)))
# ---------------- ANTES · ROTEIRO ----------------
t = cena(W('como que', 116), 'palavra', ent='zoom', texto='Antes', sub='como funcionava', tam=200)
t = cena(W('primeiro passo', 117), 'titulo', ent='feixe', rotulo='Antes · Passo 01', titulo='Roteiro', img=Q('taxis-do-marne_1'))
t0 = W('youtube', 121); cena(t0, 'fluxo', ent='subir', itens=[{'icone':'youtube','rotulo':'Procurar'},{'icone':'play','rotulo':'Assistir'},{'icone':'arquivo','rotulo':'Transcrever'}], iw=380, em=rel(t0, t0+.1, W('assistir',124), W('transcrever',126)))
t0 = W('pedacos', 127); cena(t0, 'fluxo', ent='lado', itens=[{'icone':'tesoura','rotulo':'Pegar pedaços'},{'icone':'roteiro','rotulo':'Mudar na mão'}], em=rel(t0, t0+.1, W('modificar',129)))
t = cena(W('copiada', 135), 'icones', ent='zoom', itens=[{'icone':'arquivo','rotulo':'Roteiro copiado','selo':'x'}])
t0 = W('google', 137); cena(t0, 'fluxo', ent='subir', itens=[{'icone':'lupa','rotulo':'Google'},{'icone':'nuvem','rotulo':'Site por site'},{'icone':'roteiro','rotulo':'Juntar tudo'}], iw=380, em=rel(t0, t0+.1, W('sites',140), W('juntando',143)))
t = cena(W('tres', 147), 'numero', ent='lado', icone='relogio', rotulo='um roteiro', valor='3 a 4 h', abaixo='só no roteiro')
# ---------------- ANTES · EDIÇÃO ----------------
t = cena(W('edicao', 152), 'titulo', ent='feixe', rotulo='Antes · Passo 02', titulo='Edição', img=Q('urso-soldado_1'))
t0 = W('basico', 159); cena(t0, 'icones', ent='subir', titulo='Vídeo básico', itens=[{'icone':'imagem','rotulo':'Fotos','selo':'ok'},{'icone':'filme','rotulo':'Vídeos','selo':'ok'}], em=rel(t0, W('fotos',160), W('videos',161)))
t0 = W('nao era', 163); cena(t0, 'icones', ent='lado', itens=[{'icone':'editor','rotulo':'Edição','selo':'x'},{'icone':'txt:3D','rotulo':'3D','selo':'x'},{'icone':'raio','rotulo':'Efeitos','selo':'x'}], em=rel(t0, W('edicao',164), W('3d',165), W('efeitos',166)))
t = cena(W('padrao', 168), 'palavra', ent='zoom', texto='PADRÃO')
t0 = W('ilustracoes', 171); cena(t0, 'icones', ent='subir', itens=[{'icone':'imagem','rotulo':'Ilustrações'},{'icone':'lupa','rotulo':'Canal de curiosidade'}], em=rel(t0, t0+.1, W('curiosidade',174)))
t0 = W('canais', 177); cena(t0, 'fluxo', ent='subir', itens=[{'icone':'youtube','rotulo':'Documentários'},{'icone':'tesoura','rotulo':'Achar a cena'},{'icone':'editor','rotulo':'Editar o efeito'}], iw=400, em=rel(t0, W('documentario',178), W('cena',180), W('editar',181)))
t0 = W('foto', 185); cena(t0, 'icones', ent='lado', itens=[{'icone':'lupa','rotulo':'Google'},{'icone':'imagem','rotulo':'Foto'}], em=rel(t0, t0+.1, t0+.5))
t = cena(W('editor', 187), 'tempo', ent='subir', imgs=[Q(f'taxis-do-marne_{i}') for i in range(1,6)]+[Q(f'urso-soldado_{i}') for i in range(1,6)], topo='no editor', valor='Parte por parte', dur=8)
t0 = W('ouvir', 190); cena(t0, 'icones', ent='subir', itens=[{'icone':'onda','rotulo':'Ouvir a voz'},{'icone':'imagem','rotulo':'Pôr a ilustração'},{'icone':'lupa','rotulo':'Pesquisar'}], em=rel(t0, t0+.1, W('ilustracao',193), W('pesquisando',195)))
t = cena(W('9', 196), 'numeros', ent='zoom', itens=[{'rotulo':'Vídeo','de':0,'ate':10,'suf':' min'},{'rotulo':'Trabalho','de':0,'ate':8,'suf':' h'}], dur=3)
t = cena(W('dois dias', 205), 'numero', ent='lado', icone='calendario', rotulo='vídeo elaborado', valor='2 dias', acima='até')
# ---------------- ANTES · CAPA ----------------
t = cena(W('capa', 209), 'titulo', ent='feixe', rotulo='Antes · Passo 03', titulo='Capa', img=Q('urso-soldado_5'))
t0 = W('aia', 211); cena(t0, 'icones', ent='zoom', itens=[{'icone':'cerebro','rotulo':'IA para capas','selo':'x'}])
t0 = W('efeitos', 215); cena(t0, 'icones', ent='subir', titulo='Capa caprichada', itens=[{'icone':'raio','rotulo':'Efeitos'},{'icone':'imagem','rotulo':'Textura'}], em=rel(t0, t0+.1, W('textura',219)))
t = cena(W('photoshop', 224), 'logo', ent='orbe', icone='txt:Ps', nome='Photoshop', sub='quem não sabia, não tinha esse estilo')
t0 = W('eu nao mexia', 229); cena(t0, 'icones', ent='lado', itens=[{'icone':'usuario','rotulo':'Eu'},{'icone':'txt:Ps','rotulo':'Photoshop','selo':'x'}], em=rel(t0, t0+.1, t0+.4))
t0 = W('padrao', 233); cena(t0, 'icones', ent='subir', itens=[{'icone':'txt:Ps','rotulo':'Photoshop','selo':'x'},{'icone':'imagem','rotulo':'Capa padrão','selo':'ok'}], em=rel(t0, t0+.1, W('legal',236)))
t = cena(W('complicado', 240), 'palavra', ent='zoom', texto='COMPLICADO')
# ---------------- HOJE ----------------
t = cena(W('o que mudou', 244), 'titulo', ent='orbe', rotulo='Hoje, com IA', titulo='O que mudou?')
t = cena(W('resumo', 246), 'palavra', ent='zoom', texto='Resumo', sub='bem rápido', tam=200)
t = cena(W('explicar', 250), 'chat', ent='subir', texto='Meu canal é sobre o nicho de futebol.', cps=30)
t0 = W('aula explicando', 254); cena(t0, 'icones', ent='zoom', titulo='Próximas aulas, passo a passo', itens=[{'icone':'roteiro','rotulo':'Roteiro'},{'icone':'filme','rotulo':'Vídeo'},{'icone':'imagem','rotulo':'Capa'}], em=rel(t0, W('roteiro',259), W('video',259), t0+4))
t = cena(W('resumo', 261), 'palavra', ent='zoom', texto='Só um resumo', tam=170)
t = cena(W('nicho', 264), 'logo', ent='zoom', icone='nicho', nome='Seu nicho')
t = cena(W('futebol', 266), 'logo', ent='feixe', icone='bola', nome='Nicho: futebol')
t = cena(W('pesquisa no', 271), 'logo', ent='subir', icone='youtube', nome='Pesquisa no YouTube')
t0 = W('algoritmo', 274); cena(t0, 'icones', ent='subir', itens=[{'icone':'youtube','rotulo':'Seu YouTube'},{'icone':'bola','rotulo':'Só vídeo de futebol'}], em=rel(t0, t0+.1, W('precer',280)))
t0 = W('apareceu', 283); cena(t0, 'resultados', ent='subir', busca='futebol', em=rel(t0, t0+.6, W('um milhao',286)), itens=[{'titulo':'O drible que parou o estádio','canal':'mês passado','views':1.0,'dur':'11:42'},{'titulo':'Bastidores do clássico','canal':'mês passado','views':.3,'cor':'#2b5fa8','dur':'9:15'}], destaque=0, emDestaque=1.4)
t = cena(W('modelar', 290), 'palavra', ent='zoom', texto='MODELAR', sub='não é copiar')
t = cena(W('mandar pra', 293), 'chat', ent='subir', texto='Analise este vídeo e faça um modelo para o meu canal. Não é para copiar.', cps=34)
t0 = W('pra pegar', 299); cena(t0, 'icones', ent='zoom', itens=[{'icone':'filme','rotulo':'Referência'},{'icone':'roteiro','rotulo':'Tipo de roteiro'}], em=rel(t0, t0+.1, W('tipo de roteiro',301)))
t = cena(W('versao sua', 305), 'compara', ent='lado', a={'icone':'filme','rotulo':'Vídeo que deu certo','texto':'Referência'}, b={'icone':'roteiro','rotulo':'Seu canal','texto':'Sua versão'}, meio='→')
t = cena(W('pesquisa pelo', 310), 'chat', ent='subir', texto='Procure os vídeos mais virais do nicho de futebol no YouTube.', cps=34)
t = cena(W('entrar no youtube', 316), 'logo', ent='subir', icone='youtube', nome='Ela entra no YouTube', sub='e faz a pesquisa por você')
t = cena(W('tres semanas', 321), 'numero', ent='lado', icone='calendario', rotulo='filtro', valor='3 semanas', abaixo='até hoje')
t = cena(W('um milhao', 326), 'resultados', ent='subir', busca='futebol · últimas 3 semanas', itens=[{'titulo':'A virada mais louca do ano','canal':'há 3 semanas','views':2.1,'dur':'12:30'},{'titulo':'O goleiro que fez gol','canal':'há 3 semanas','views':1.4,'cor':'#2b5fa8','dur':'10:05'},{'titulo':'5 jogadores esquecidos','canal':'há 2 semanas','views':1.0,'cor':'#7a3fb8','dur':'14:48'}], destaque=0, emDestaque=6)
t0 = W('garantido', 334); cena(t0, 'icones', ent='zoom', itens=[{'icone':'grafico','rotulo':'Provável','selo':'ok'},{'icone':'estrela','rotulo':'Garantido','selo':'x'}], em=[0,.5])
t = cena(W('esse video deu', 336), 'resultados', ent='subir', busca='os mais virais', itens=[{'titulo':'A virada mais louca do ano','views':2.1},{'titulo':'O goleiro que fez gol','views':1.4,'cor':'#2b5fa8'},{'titulo':'5 jogadores esquecidos','views':1.0,'cor':'#7a3fb8'}], em=rel(W('esse video deu',336), W('esse video deu',336)+.3, W('esse video deu',338), W('tanto',341)), destaque=0, emDestaque=5)
t = cena(W('perdendo', 345), 'compara', ent='feixe', a={'icone':'relogio','rotulo':'Antes','texto':'Horas procurando'}, b={'icone':'claude','rotulo':'Hoje','texto':'A IA procura'}, meio='→')
t = cena(W('tema', 350), 'logo', ent='zoom', icone='estrela', nome='Tema do vídeo')
t = cena(W('roteiro do seu', 356), 'chat', ent='subir', texto='Crie o roteiro no formato do meu canal.', cps=30)
t0 = W('nao pode copiar', 359); cena(t0, 'icones', ent='zoom', itens=[{'icone':'arquivo','rotulo':'Copiar','selo':'x'},{'icone':'roteiro','rotulo':'Sua versão','selo':'ok'}], em=rel(t0, t0+.1, W('versao sua',362)))
# ---------------- HOJE · EDIÇÃO ----------------
t = cena(W('parte da edicao', 366), 'titulo', ent='feixe', rotulo='Hoje · Edição', titulo='Vídeo de referência', img=Q('teste-astronautas_1'))
t = cena(W('video de referencia', 370), 'imagem', ent='zoom', img=Q('taxis-do-marne_2'), texto='Edição de um canal que você gosta.')
t = cena(W('quero fazer o estilo', 375), 'chat', ent='subir', texto='Quero o estilo de edição igual ao deste vídeo.', anexos=[Q('taxis-do-marne_3')], cps=32)
t = cena(W('frame', 379), 'tempo', ent='zoom', imgs=[Q(f'taxis-do-marne_{i}') for i in range(1,6)]+[Q(f'urso-soldado_{i}') for i in range(1,6)], topo='ela aprende', valor='Frame a frame', total=360, dur=3)
t0 = W('musica', 381); cena(t0, 'icones', ent='subir', itens=[{'icone':'musica','rotulo':'Música'},{'icone':'filme','rotulo':'Transição'},{'icone':'onda','rotulo':'Efeitos sonoros'}], em=rel(t0, t0+.1, W('transicao',382), W('efeito',383)))
t = cena(W('aplicar', 387), 'imagem', ent='zoom', img=Q('urso-soldado_2'), texto='Aplica tudo no seu vídeo.')
t0 = W('jogadas', 391); cena(t0, 'icones', ent='subir', titulo='Estilo do seu canal', itens=[{'icone':'bola','rotulo':'Jogadas'},{'icone':'usuario','rotulo':'Jogadores'},{'icone':'imagem','rotulo':'Ilustrações'}], em=rel(t0, t0+.1, W('pessoa',394), W('ilustracao',397)))
t0 = W('baixar o video', 400); cena(t0, 'fluxo', ent='lado', itens=[{'icone':'youtube','rotulo':'Vídeo'},{'icone':'download','rotulo':'Baixar'},{'icone':'claude','rotulo':'Mandar pra IA'}], iw=380, em=rel(t0, t0, W('baixar',402), W('mandar',404)))
t = cena(W('mais legal', 405), 'palavra', ent='zoom', texto='O mais legal', tam=180)
t = cena(W('manda os arquivos', 410), 'chat', ent='subir', texto='Me mande os arquivos que eu preciso para você construir o vídeo.', cps=36)
t = cena(W('link por link', 415), 'lista', ent='subir', titulo='Arquivos para baixar', itens=['Lance 1 — youtube.com/watch?v=…','Lance 2 — youtube.com/watch?v=…','Entrevista — youtube.com/watch?v=…','Foto do estádio (PNG)','Escudo do time (PNG)','Torcida — youtube.com/watch?v=…'], colunas=1, stagger=.35)
t0 = W('copiar esse link', 422); cena(t0, 'fluxo', ent='zoom', itens=[{'icone':'link','rotulo':'Copiar link'},{'icone':'download','rotulo':'Baixar'},{'icone':'claude','rotulo':'Mandar'}], iw=360, em=rel(t0, t0, W('baixar',423), W('mandar',424)))
t0 = W('fotos em png', 427); cena(t0, 'icones', ent='subir', titulo='Tudo o que vai no vídeo', itens=[{'icone':'filme','rotulo':'Vídeos'},{'icone':'imagem','rotulo':'Fotos PNG'},{'icone':'musica','rotulo':'Música'},{'icone':'marca','rotulo':'Logo e marca d’água'}], em=rel(t0, t0-.3 if False else t0, t0+.6, W('musica',433), W('logo',439)))
t = cena(W('marca', 440), 'logo', ent='zoom', icone='marca', nome='Marca d’água do canal')
t = cena(W('construir tudo', 444), 'pasta', ent='zoom', rotulo='meu-video', arquivos=['lances.mp4','fotos.png','musica.mp3','logo.png'])
# ---------------- VOZ ----------------
t0 = W('nao gera voz', 448); cena(t0, 'icones', ent='feixe', itens=[{'icone':'claude','rotulo':'Claude'},{'icone':'mic','rotulo':'Gerar voz','selo':'x'}], em=rel(t0, t0+.1, t0+.5))
t = cena(W('eleven', 451), 'logo', ent='zoom', icone='onda', nome='ElevenLabs', sub='cria a narração')
t0 = W('roteiro jogando', 453); cena(t0, 'fluxo', ent='subir', itens=[{'icone':'roteiro','rotulo':'Roteiro'},{'icone':'onda','rotulo':'ElevenLabs'},{'icone':'mic','rotulo':'Voz pronta'}], iw=380, em=rel(t0, t0, W('eleven',454), W('voz',457)))
t = cena(W('baixa', 455), 'pasta', ent='lado', rotulo='projeto completo', arquivos=['narracao.mp3','lances.mp4','fotos.png','logo.png'])
t = cena(W('video perfeito', 462), 'cartoes', ent='orbe', modo='leque', imgs=[Q('taxis-do-marne_4'),Q('urso-soldado_3'),Q('taxis-do-marne_5')], selos=['ok','ok','ok'], emSelos=1.0)
# ---------------- FECHO ----------------
t = cena(W('incrivel', 469), 'palavra', ent='zoom', texto='INCRÍVEL', sub='o que a IA faz hoje')
t = cena(W('tranquilo', 475), 'logo', ent='zoom', icone='ok', nome='Pode ficar tranquilo')
t0 = W('editor', 477); cena(t0, 'icones', ent='subir', itens=[{'icone':'editor','rotulo':'Editor','selo':'x'},{'icone':'claude','rotulo':'Só o Claude','selo':'ok'}], em=rel(t0, t0+.1, W('cloud',482)))
t0 = W('baixar', 484); cena(t0, 'fluxo', ent='lado', itens=[{'icone':'youtube','rotulo':'Exemplo'},{'icone':'download','rotulo':'Baixar'},{'icone':'claude','rotulo':'Mandar pro Claude'}], iw=400, em=rel(t0, t0-.4, t0+.1, W('mandar',486)))
t = cena(W('celular', 489), 'logo', ent='zoom', icone='celular', nome='Até pelo celular')
t = cena(W('era isso', 496), 'titulo', ent='feixe', rotulo='Até a', titulo='Próxima aula')

C.sort(key=lambda c: c['t'])
# segurança: nenhuma cena com menos de 1,2 s (junta com a seguinte se precisar)
lim = []
for c in C:
    if lim and c['t'] - lim[-1]['t'] < 1.2: print('AVISO cena curta', lim[-1]['t'], lim[-1]['tipo'], '→', c['t'], c['tipo'])
    lim.append(c)
for c in C:  # garante 'em' sem negativos
    if 'em' in c: c['em'] = [max(0, x) for x in c['em']]
dur = round(PAL[-1]['e'] + 1.2, 2)
R = {'base': '../', 'audio': '../videos/aula-claude/audio/narracao.mp3', 'duracao': dur, 'cenas': C,
     'som': {'trilhas': [{'t':0,'nome':'animada'},{'t':W('dinheiro',30),'nome':'tensao'},{'t':W('hoje',52),'nome':'animada'},{'t':W('exemplo',93),'nome':'neutra'},
                         {'t':W('primeiro passo',117),'nome':'neutra'},{'t':W('o que mudou',244),'nome':'animada'},{'t':W('parte da edicao',366),'nome':'neutra'},
                         {'t':W('incrivel',469),'nome':'animada'}],
             'cortes': [{'t':W('estrutura',40),'dur':.9},{'t':W('complicado',240),'dur':1.0},{'t':W('consegue fazer tudo',83),'dur':.8}],
             'sfx': [{'t':W('hoje',52)-1.6,'nome':'riser','db':-15},{'t':W('o que mudou',244)-1.6,'nome':'riser','db':-15},
                     {'t':W('10',47)+.3,'nome':'contador','db':-20},{'t':W('video perfeito',462)+1.0,'nome':'ding','db':-17}]}}
open(os.path.join(AQUI, '..', 'roteiro.js'), 'w').write('// Gerado por build/roteiro.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
ds = [b['t'] - a['t'] for a, b in zip(C, C[1:])]
print(f'{len(C)} cenas em {dur:.0f} s; duração média {sum(ds)/len(ds):.1f} s; maiores:', sorted([(round(d,1), C[i]['t'], C[i]['tipo']) for i, d in enumerate(ds)], reverse=True)[:12])
