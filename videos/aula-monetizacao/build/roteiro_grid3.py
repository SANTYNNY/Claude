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

open(os.path.join(AQUI, '..', 'roteiro-grid3.js'), 'w').write('// Gerado por build/roteiro_grid3.py — edite lá, não aqui.\nwindow.ROTEIRO=' + json.dumps(R, ensure_ascii=False, indent=0) + ';\n')
print(len(LEG), 'legendas;', sum(1 for c in R['cenas'] if c.get('chamadas')), 'cenas com chamadas')
