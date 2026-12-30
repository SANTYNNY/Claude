"""Versão grid3 (aula séria e didática) da aula de monetização.
Parte do roteiro.js do grid1 (rode build/roteiro.py antes) e acrescenta: edição grid3, partes no topo,
legenda da fala com palavras-chave e chamadas numeradas nas telas. Saída: ../roteiro-grid3.js"""
import json, os, re, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(AQUI, '..', 'roteiro.js')).read()
R = json.loads(s[s.index('{'):s.rindex('}') + 1])
PAL = json.load(open(os.path.join(AQUI, 'palavras.json')))
R['edicao'] = 'grid3'
R.pop('aula', None)

# ---------- partes (topo) ----------
R['partes'] = [{'t': 0, 'nome': 'Aula 03 · Monetização'}, {'t': 21.5, 'nome': 'Parte 1 · Visualizações'}, {'t': 136.8, 'nome': 'Parte 2 · Como sacar'},
               {'t': 269.6, 'nome': 'Parte 3 · Como o YouTube paga'}, {'t': 319.5, 'nome': 'Parte 4 · Outras formas'}, {'t': 496.6, 'nome': 'Fechamento'}]

# ---------- legenda da fala ----------
CORR = {'adjacente': 'AdSense', 'adjacência': 'AdSense', 'decência': 'AdSense', 'creatos,': 'Husky,', 'creatos': 'Husky', 'roche,': '', 'pim,': 'PIN,', 'dino': 'dinheiro',
        'volumis': 'volumes', 'tarem': 'estarem'}
CHAVE = ['monetiz', 'inscritos', 'seguidores', 'horas', 'visualiza', 'adsense', 'husky', 'remessa', 'dólar', 'dolar', 'membro', 'parceria', 'cta', 'produto', 'taxa',
         'tarifa', 'iof', 'shorts', 'e-mail', 'descrição', 'nicho', 'faturamento', 'pagamento', 'fechamento', 'audiência']
UN = {'mil', 'milhão', 'milhões', 'horas', 'dólares', 'reais', '%', 'meses', 'anos'}
def limpa(w):
    k = w.lower()
    return CORR.get(k, w)
def frase(ws):
    out, i = [], 0
    while i < len(ws):
        w = ws[i]
        if not w: i += 1; continue
        n = w.lower().strip('.,?!')
        if re.search(r'\d', w):
            g = [w]
            while i + 1 < len(ws) and ws[i + 1].lower().strip('.,?!') in UN: i += 1; g.append(ws[i])
            out.append('<em>' + ' '.join(g) + '</em>')
        elif any(n.startswith(c) for c in CHAVE): out.append('<em>' + w + '</em>')
        else: out.append(w)
        i += 1
    t = ' '.join(out).replace(' ,', ',')
    return t[0].upper() + t[1:] if t and t[0] != '<' else t
LEG, cur = [], []
for i, p in enumerate(PAL):
    cur.append(p)
    fim = p['w'].endswith(('.', '?', '!', ','))
    gap = PAL[i + 1]['s'] - p['e'] if i + 1 < len(PAL) else 9
    if (fim and len(cur) >= 4) or len(cur) >= 9 or gap > .55 or i == len(PAL) - 1:
        ws = [limpa(q['w']) for q in cur]
        txt = frase(ws).rstrip(',')
        if LEG and not LEG[-1]['_fim'] and txt[:1].isupper() and not txt.startswith(('Husky','AdSense','YouTube','Remessa','IOF','CTA','PIN')): txt = txt[0].lower() + txt[1:]
        LEG.append({'t': round(max(0, cur[0]['s'] - .08), 2), 'f': round(p['e'] + .35, 2), 'txt': txt, '_fim': cur[-1]['w'].endswith(('.', '?', '!'))}); cur = []
for a, b in zip(LEG, LEG[1:]):
    a['f'] = min(a['f'], b['t'])
for l in LEG: l.pop('_fim')
R['legendas'] = LEG
# calendários menores, para a legenda não cobrir a última linha
for c in R['cenas']:
    if c['tipo'] == 'calendario': c.setdefault('w', 940); c.setdefault('h', 700)

# ---------- chamadas nas telas (coordenadas da janela, medidas com a sonda) ----------
def cena(t0, tipo):
    for c in R['cenas']:
        if abs(c['t'] - t0) < .6 and c['tipo'] == tipo: return c
    raise ValueError((t0, tipo))
c = cena(51.44, 'ytstudio'); c['passo'] = '1 de 3'
c['chamadas'] = [{'t': .4, 'x': 70, 'y': 644, 'w': 175, 'titulo': 'Abra Monetização', 'texto': 'No menu da esquerda do <b>YouTube Studio</b>.'},
                 {'t': 2.0, 'x': 1290, 'y': 465, 'w': 150, 'h': 70, 'titulo': 'Requisito 1', 'texto': '<span class="v">1.000 inscritos</span> no canal.'},
                 {'t': 3.4, 'x': 1290, 'y': 615, 'w': 150, 'h': 70, 'titulo': 'Requisito 2', 'texto': '<span class="v">4.000 horas</span> assistidas em 12 meses.'},
                 {'t': 5.0, 'x': 440, 'y': 726, 'w': 140, 'h': 66, 'titulo': 'Clique em Aplicar', 'texto': 'O botão acende quando os dois ficam completos.'}]
c = cena(68.2, 'ytstudio'); c['passo'] = '2 de 3'; c.pop('foco', None)
c['chamadas'] = [{'t': .5, 'x': 1300, 'y': 632, 'w': 230, 'h': 70, 'titulo': 'A meta dobra', 'texto': 'De <b>4.000</b> para <span class="a">8.000 horas</span>.'},
                 {'t': 4.0, 'x': 500, 'y': 790, 'titulo': 'Quando muda', 'texto': 'A partir de <b>1º de fevereiro de 2027</b>.'}]
c = cena(158.52, 'youtube')
c['chamadas'] = [{'t': .6, 'x': 330, 'y': 420, 'titulo': 'Assista um tutorial', 'texto': 'Pesquise “como configurar o pagamento do <b>AdSense</b>”.'},
                 {'t': 2.2, 'x': 300, 'y': 774, 'titulo': 'Siga o passo a passo', 'texto': 'Conta, <b>código PIN</b> e forma de pagamento.'}]
c = cena(394.86, 'ytcanal'); c.pop('foco', None)
c['chamadas'] = [{'t': 1.2, 'x': 520, 'y': 599, 'w': 180, 'h': 56, 'titulo': 'Botão Seja membro', 'texto': 'Aparece na página do canal quando você libera o recurso.'},
                 {'t': 8.4, 'x': 360, 'y': 344, 'titulo': 'Escolha os níveis', 'texto': 'Ex.: <b>R$ 2</b> e <b>R$ 5</b> por mês, cada um com benefícios.'},
                 {'t': 10.6, 'x': 400, 'y': 557, 'w': 260, 'h': 54, 'titulo': 'O fã clica em Participar', 'texto': 'E paga <span class="v">todo mês</span> para o canal.'}]
c = cena(449.02, 'ytvideo')
c['chamadas'] = [{'t': 3.0, 'x': 50, 'y': 610, 'w': 670, 'h': 40, 'titulo': 'Contato na descrição', 'texto': 'Deixe um <span class="v">e-mail</span> para as empresas falarem com você.'},
                 {'t': 4.6, 'x': 230, 'y': 574, 'titulo': 'WhatsApp?', 'texto': 'Funciona, mas <b>e-mail fica mais profissional</b>.'}]
c = cena(97.92, 'ytcanal')
c['chamadas'] = [{'t': .9, 'x': 520, 'y': 840, 'titulo': 'O vídeo que viralizou', 'texto': 'Um só vídeo pode fazer o canal bater as horas.'},
                 {'t': 2.0, 'x': 230, 'y': 962, 'titulo': 'As views sobem', 'texto': 'Cada visualização conta para os <span class="v">requisitos</span>.'}]

# ---------- cenas no desenho do grid3 (prévia aprovada grid3/proposta/) ----------
def frase_caso(t):
    ws = t.split()
    return ' '.join(w if (len(w) <= 4 and len(ws) == 1) else w.lower() for w in ws).capitalize() if len(ws) > 1 else (t if len(t) <= 4 else t.capitalize())
def lado(o):
    d = {'nome': o.get('rotulo', '')}
    for q in ('valor', 'de', 'ate', 'pre', 'suf', 'dec', 'dur', 'sub', 'icone'):
        if q in o: d[q] = o[q]
    if o.get('cor') in ('verde', 'acc'): d['cor'] = o['cor']
    return d
BASE = ('t', 'ent', 'tr', 'som', 'fx', 'fxEm', 'chamadas', 'passo', 'marca')
def converte(c):
    tp, n = c['tipo'], {k: c[k] for k in BASE if k in c}
    if tp == 'titulo':
        n.update(tipo='g3secao', rotulo=c.get('rotulo', ''), titulo=c.get('titulo', ''), sub=c.get('sub', ''))
    elif tp == 'palavra':
        n.update(tipo='g3frase', texto=frase_caso(c['texto']), sub=c.get('sub', ''))
    elif tp == 'numero':
        n.update(tipo='g3dado', sobre=c.get('acima', ''), rotulo=c.get('rotulo', ''), abaixo=c.get('abaixo', ''), icone=c.get('icone') or c.get('img'))
        for q in ('valor', 'de', 'ate', 'pre', 'suf', 'dec', 'dur'):
            if q in c: n[q] = c[q]
        if c.get('cor') in ('#22c55e', 'verde'): n['cor'] = 'verde'
    elif tp in ('icones', 'numeros'):
        its = [{q: o[q] for q in ('icone', 'rotulo', 'selo', 'emSelo', 'sub', 'valor') if q in o} for o in c['itens']]
        n.update(tipo='g3lista', manchete=c.get('titulo', ''), itens=its)
        if 'em' in c: n['em'] = c['em']
    elif tp == 'fluxo':
        n.update(tipo='g3linha', passos=[{'icone': o['icone'], 'titulo': o['rotulo']} for o in c['itens']])
        if 'em' in c: n['em'] = c['em']
    elif tp == 'ladoalado':
        n.update(tipo='g3regras', manchete=c.get('titulo', ''), a=lado(c['a']), b=lado(c['b']), meio=c.get('meio', '→'))
        if 'em' in c: n['em'] = c['em']
    elif tp == 'compara':
        a, b = c['a'], c['b']
        n.update(tipo='g3regras', meio='vs', a={'nome': a['rotulo'], 'icone': a.get('icone'), 'linhas': [{'k': a.get('texto', '')}], 'nota': a.get('tag'), 'cor': 'cinza'},
                 b={'nome': b['rotulo'], 'icone': b.get('icone'), 'linhas': [{'k': b.get('texto', '')}], 'nota': b.get('tag'), 'cor': 'acc'})
        if 'em' in c: n['em'] = c['em']
    else:
        return c
    return n
R['cenas'] = [converte(c) for c in R['cenas']]

# cenas feitas à mão (iguais às fotos da prévia)
c = cena(5.5, 'g3secao'); c.clear(); c.update(t=5.5, tipo='g3abertura', ent='feixe', rotulo='Aula 03 — Monetização', titulo='Como ganhar\nno YouTube', sub='As 4 rendas de um canal e o caminho do dinheiro até a sua conta.',
    itens=[{'titulo': 'Visualizações', 'sub': 'requisitos e quanto paga', 'icone': 'olho'}, {'titulo': 'Vender produtos', 'sub': 'o CTA no meio do vídeo'}, {'titulo': 'Seja membro', 'sub': 'renda fixa todo mês'}, {'titulo': 'Parcerias', 'sub': 'as empresas chegam até você'}], emAtivo=[1.2])
c = cena(73.1, 'g3regras'); em = c.get('em'); c.update(sobre='O que muda em 1º de fevereiro de 2027', manchete='As horas assistidas dobram', meio='→',
    a={'selo': 'Até janeiro/2027', 'nome': 'Regra atual', 'linhas': [{'k': 'Inscritos', 'v': '1.000'}, {'k': 'Horas assistidas', 'v': '4.000', 'risca': True}, {'k': 'Shorts (views)', 'v': '10 mi'}]},
    b={'selo': 'A partir de fevereiro/2027', 'nome': 'Regra nova', 'linhas': [{'k': 'Inscritos', 'v': '1.000', 'igual': True}, {'k': 'Horas assistidas', 'v': '8.000', 'cor': 'verde', 'x2': True, 'destaque': True}, {'k': 'Shorts (views)', 'v': '20 mi', 'cor': 'verde', 'x2': True}]})
c = cena(276.86, 'g3linha'); c.update(sobre='O caminho do dinheiro', manchete='Do vídeo até a sua conta', passos=[
    {'icone': 'youtube', 'titulo': 'Você ganha', 'sub': 'views do mês inteiro', 'data': 'Mês 1'},
    {'icone': 'calendario', 'titulo': 'Fechamento', 'sub': 'o Google fecha o mês anterior', 'data': 'Dia 7 a 12'},
    {'icone': 'dinheiro', 'titulo': 'Saldo no AdSense', 'sub': 'esse é o valor que conta', 'data': 'Mês seguinte'}])
c = cena(163.76, 'g3linha'); c.update(sobre='Para sacar', manchete='O dinheiro passa por 4 etapas', passos=[
    {'icone': 'youtube', 'titulo': 'YouTube', 'sub': 'você ganha em dólar'}, {'icone': 'dinheiro', 'titulo': 'AdSense', 'sub': 'o saldo fica aqui'},
    {'icone': 'img:logos/husky.png', 'titulo': 'Husky / Remessa', 'sub': 'converte para real'}, {'icone': 'real', 'titulo': 'Sua conta', 'sub': 'dinheiro no Brasil'}])
c = cena(101.26, 'cartoes'); c.clear(); c.update(t=101.26, tipo='g3dados', ent='feixe', sobre='Somando vários vídeos', manchete='Cada vídeo soma horas', capa='capas/curiosidade/orkut-renascimento.jpg', nome='Orkut: o renascimento?',
    stats=[{'k': 'Visualizações', 'de': 0, 'ate': 50, 'suf': ' mil', 'dur': 1.2}, {'k': 'Horas', 'de': 0, 'ate': 2500, 'suf': ' h', 'dur': 1.6}],
    grafico={'titulo': 'Horas assistidas · últimos 30 dias', 'eixo': ['4.000 h', '2.700 h', '1.300 h'], 'marca': {'txt': 'um vídeo bateu 50 mil'}}, emGrafico=.5, durGrafico=2.4)

open(os.path.join(AQUI, '..', 'roteiro-grid3.js'), 'w').write('// Gerado por build/roteiro_grid3.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
print(len(LEG), 'legendas;', sum(1 for c in R['cenas'] if c.get('chamadas')), 'cenas com chamadas')
