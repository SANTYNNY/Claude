#!/usr/bin/env python3
"""Gera o índice do cérebro (cerebro/indice.json) e a biblioteca visual (cerebro/biblioteca-visual.html).

Lê todos os .md do cérebro, acha cada código (E.., M.., C.., CEN-.., FX.., V..) nas tabelas e liga cada um
à sua imagem: rostos e poses recortados das fichas do elenco, curvas recortadas da folha de curvas,
miniaturas de cenário, elenco, paletas e vídeos de referência.

Uso: python3 cerebro/7-motor/ferramentas/gerar_biblioteca_visual.py
Rode de novo sempre que acrescentar algo à biblioteca (personagem, cenário, ficha, miniatura).
"""
import json, re, pathlib, html
from PIL import Image

CER = pathlib.Path(__file__).resolve().parents[2]
IMG = CER / 'biblioteca-visual'
IMG.mkdir(exist_ok=True)
rel = lambda p: str(pathlib.Path(p).relative_to(CER))

# ---------- 1. códigos nas tabelas dos .md ----------
COD = re.compile(r'^\|\s*\*{0,2}((?:CEN-\d{2,3})|(?:FX\d{2})|(?:[EMCV]\d{2}))\*{0,2}\s*\|(.*)$')
TIPO = {'E': 'expressão', 'M': 'movimento', 'C': 'câmera', 'V': 'curva', 'FX': 'efeito', 'CEN': 'cenário'}
itens = {}
for md in sorted(CER.rglob('*.md')):
    if 'decupagem' in md.parts:
        continue
    secao = ''
    for ln in md.read_text(encoding='utf-8').splitlines():
        if ln.startswith('#'):
            secao = ln.strip('# ').strip()
        m = COD.match(ln)
        if not m:
            continue
        cod, resto = m.group(1), m.group(2)
        cel = [re.sub(r'\*\*|`', '', c).strip() for c in resto.split('|')]
        cel = [c for c in cel if c]
        if not cel:
            continue
        pre = 'CEN' if cod.startswith('CEN') else ('FX' if cod.startswith('FX') else cod[0])
        it = itens.setdefault(cod, {'codigo': cod, 'tipo': TIPO[pre], 'nome': '', 'descricao': '', 'docs': [], 'imagens': []})
        doc = f'{rel(md)}#{secao}' if secao else rel(md)
        if not it['nome'] and len(cel[0]) < 60:
            it['nome'] = cel[0]
            it['descricao'] = ' · '.join(cel[1:])[:400]
        elif len(' · '.join(cel)) > len(it['descricao']) and not it['descricao']:
            it['descricao'] = ' · '.join(cel)[:400]
        if doc not in it['docs']:
            it['docs'].append(doc)

# curva padrão de cada câmera (mesma tabela de build/roteiro.py e 09-curvas-de-movimento)
CAMV = {'C01': 'V02', 'C02': 'V04', 'C03': 'V05', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02',
        'C11': 'V04', 'C14': 'V08', 'C15': 'V04'}
for c, v in CAMV.items():
    if c in itens:
        itens[c]['motor'] = f'curva {v}'

# ---------- 2. rostos e poses (recortes da ficha de referência) ----------
FICHAS = CER / '2-personagens' / 'fichas'
ref = FICHAS / 'taxis-lulu.png'
W, H, TOP, COLS = 256, 460, 70, 7
EXPS = [('neutro', 'E01'), ('deboche', 'E02'), ('feliz', 'E03'), ('choque', 'E04'), ('preocupado', 'E05'), ('bravo', 'E06'),
        ('grito', 'E07'), ('esforco', 'E08'), ('tedio', 'E09'), ('possuido', 'E10'), ('descolado', 'E11'), ('furia', 'E12'),
        ('alivio', 'E13'), ('nervoso', 'E14'), ('determinado', 'E15'), ('espanto', 'E16'), ('sono', 'E17'), ('desconfiado', 'E18'),
        ('revira', 'EX-revira'), ('malicia', 'EX-malicia'), ('piscada', 'EX-piscada')]
POSES = ['parado', 'cintura', 'acenando', 'cruzados', 'apontando', 'punho', 'botao', 'bebendo', 'segurando', 'encolhido',
         'puxando', 'comemora', 'erguendo']
POSE_NOME = ['Parado', 'Mão na cintura', 'Acenando', 'Braços cruzados', 'Apontando', 'Punho erguido', 'Aperta o botão',
             'Bebendo (canudo)', 'Mostrando objeto', 'Encolhido', 'Puxando (esforço)', 'Comemorando', 'Erguendo ao céu']
if ref.exists():
    F = Image.open(ref).convert('RGB')
    (IMG / 'rostos').mkdir(exist_ok=True); (IMG / 'poses').mkdir(exist_ok=True)
    cell = lambda i: ((i % COLS) * W, TOP + (i // COLS) * H)
    for i, (motor, cod) in enumerate(EXPS):
        x, y = cell(i)
        out = IMG / 'rostos' / f'{cod}.png'
        F.crop((x + 18, y + 4, x + W - 18, y + 230)).save(out)
        it = itens.setdefault(cod, {'codigo': cod, 'tipo': 'expressão', 'nome': motor, 'descricao': 'Expressão extra do motor (fora da lista E01–E18 das referências).', 'docs': ['2-personagens/03-expressoes.md'], 'imagens': []})
        it['motor'] = f"exp:'{motor}'"
        it['imagens'].insert(0, rel(out))
    for j, (p, nome) in enumerate(zip(POSES, POSE_NOME)):
        x, y = cell(len(EXPS) + j)
        out = IMG / 'poses' / f'{p}.png'
        F.crop((x, y, x + W, y + H)).save(out)
        itens[f'POSE-{p}'] = {'codigo': f'POSE-{p}', 'tipo': 'pose', 'nome': nome, 'motor': f"pose:'{p}'",
                              'descricao': 'Pose de corpo do motor. Troca com curva V10 (6–8 quadros).',
                              'docs': ['3-movimento/04-movimentos.md#Poses no motor (campo `pose`)'], 'imagens': [rel(out)]}

# ---------- 2b. ações do corpo M13–M29 (folhas do motor + quadros dos originais) ----------
for pasta in (CER / '3-movimento' / 'acoes', CER / '5-referencias' / 'acoes-do-corpo'):
    for f in sorted(pasta.glob('M*')):
        for cod in re.findall(r'M\d{2}', f.stem.split('-ref')[0]):
            if cod in itens and rel(f) not in itens[cod]['imagens']:
                itens[cod]['imagens'].append(rel(f))
POSE_ACAO = {'golpe': 'M13', 'golpe1': 'M13', 'cavando': 'M14', 'carregando': 'M15', 'carregando_baixo': 'M16', 'empurrando': 'M17',
             'girando': 'M18', 'batendo': 'M19', 'comendo': 'M20', 'bebendo_caneca': 'M21', 'arremessando': 'M22', 'binoculo': 'M23',
             'pendurado': 'M24', 'arrastando': 'M25', 'atingido': 'M26', 'correndo': 'M27', 'digitando': 'M28'}
for p, cod in POSE_ACAO.items():
    if cod in itens:
        itens[cod]['motor'] = (itens[cod].get('motor', '') + ' ' if itens[cod].get('motor') else '') + f"pose:'{p}'"
        itens[f'POSE-{p}'] = {'codigo': f'POSE-{p}', 'tipo': 'pose', 'nome': itens[cod]['nome'], 'motor': f"pose:'{p}'",
                              'descricao': f'Ação do corpo {cod} (7-motor/acoes-corpo.js).', 'docs': ['3-movimento/10-acoes-do-corpo.md'],
                              'imagens': [i for i in itens[cod]['imagens'] if '/acoes/' in i][:1]}

# ---------- 3. curvas V01–V17 (recortes da folha de curvas) ----------
cv = CER / '3-movimento' / 'curvas-implementadas.png'
if cv.exists():
    C = Image.open(cv).convert('RGB'); (IMG / 'curvas').mkdir(exist_ok=True)
    pos = [(55 + i * 306, 44) for i in range(6)] + [(55 + i * 306, 340) for i in range(6)] + [(208 + i * 306, 636) for i in range(5)]
    for k, (x, y) in enumerate(pos, 1):
        cod = f'V{k:02d}'; out = IMG / 'curvas' / f'{cod}.png'
        C.crop((x, y, x + 282, y + 272)).save(out)
        if cod in itens:
            itens[cod]['imagens'].insert(0, rel(out))

# ---------- 4. cenários (miniaturas do motor) ----------
for f in sorted((CER / '4-cenarios' / 'miniaturas').glob('CEN-*.jpg')):
    cod = f.name.split('_')[0]
    if cod in itens:
        itens[cod]['imagens'].append(rel(f))

# quadro-chave de referência de cada CEN (índice na lista ordenada de 5-referencias/quadros-chave/<vídeo>/)
REFQ = {'CEN-01': 0, 'CEN-02': 2, 'CEN-03': 4, 'CEN-04': 7, 'CEN-06': 22, 'CEN-07': 19, 'CEN-08': 12,
        'CEN-09': 16, 'CEN-10': 10, 'CEN-11': 5, 'CEN-12': 1, 'CEN-13': 11, 'CEN-15': 29,
        'CEN-16': 2, 'CEN-17': 3, 'CEN-18': 6, 'CEN-19': 14, 'CEN-20': 1, 'CEN-21': 7,
        'CEN-22': 1, 'CEN-23': 4, 'CEN-24': 14, 'CEN-25': 15, 'CEN-26': 11,
        'CEN-27': 0, 'CEN-28': 5, 'CEN-29': 2, 'CEN-30': 13, 'CEN-31': 8, 'CEN-32': 20, 'CEN-33': 16}
# referência visual dos cenários das análises: folha de contato do vídeo de origem
ORIG = {range(1, 9): '01-astronautas', range(9, 16): '02-arvore-1guerra', range(16, 22): '03-espinho-volante',
        range(22, 27): '04-dashcam-motoristas', range(27, 34): '05-cela-rosa'}
for cod, it in itens.items():
    if it['tipo'] == 'cenário':
        n = int(cod[4:])
        for r, v in ORIG.items():
            if n in r:
                it['referencia'] = f'5-referencias/folhas-de-contato/{v}/'
                qs = sorted((CER / '5-referencias' / 'quadros-chave' / v).glob('*.jpg'))
                if cod in REFQ and REFQ[cod] < len(qs):
                    it['imagens'].insert(0, rel(qs[REFQ[cod]]))
                    it['nota_imagem'] = 'primeira imagem = quadro do vídeo ORIGINAL (referência principal); as outras = nossas peças do motor'

# ---------- 5. elenco ----------
elenco = []
DESENHO = ('papel', 'cor', 'esc', 'hair', 'peito', 'bigode', 'oculos', 'calca', 'badge', 'prop', 'exp', 'pose')
for j in sorted(FICHAS.glob('*-elenco.json')):
    proj = j.name.split('-')[0]
    for c in json.loads(j.read_text()):
        png = FICHAS / f"{proj}-{c['id']}.png"
        ims = []
        if png.exists():
            (IMG / 'personagens').mkdir(exist_ok=True)
            corte = IMG / 'personagens' / f"{proj}-{c['id']}.png"
            Image.open(png).convert('RGB').crop((0, TOP, W, TOP + H - 44)).save(corte)
            ims = [rel(corte), rel(png)]
        elenco.append({'codigo': f"PER-{proj}-{c['id']}", 'tipo': 'personagem', 'nome': c.get('nome', c['id']),
                       'projeto': proj, 'descricao': ' · '.join(f'{k}: {v}' for k, v in c.items() if k in DESENHO),
                       'docs': ['2-personagens/elenco.md'], 'imagens': ims})

# ---------- 6. referências ----------
refs = []
for d in sorted((CER / '5-referencias' / 'folhas-de-contato').iterdir()):
    fs = sorted(d.glob('*.jpg'))
    refs.append({'codigo': f'REF-{d.name[:2]}', 'tipo': 'referência', 'nome': d.name, 'descricao': f'{len(fs)} folhas de contato (3 quadros/s) e quadros-chave.',
                 'docs': [f'5-referencias/decupagem/{d.name}.md'], 'imagens': [rel(f) for f in fs[:2]]})

# ---------- 7. cores ----------
B = json.loads((CER / 'biblioteca.json').read_text())
cores = [{'codigo': f'COR-{k}', 'tipo': 'cor', 'nome': k, 'hex': v, 'docs': ['1-estilo/07-paleta-luz-texturas.md'], 'imagens': [], 'descricao': v}
         for k, v in B['cores_personagem'].items() if isinstance(v, str)]
paletas = []
for k, v in B['paletas_clima'].items():
    hx = re.findall(r'#[0-9A-Fa-f]{6}', json.dumps(v))
    paletas.append({'codigo': f'PAL-{k}', 'tipo': 'paleta', 'nome': k.replace('_', ' '), 'hexes': hx, 'descricao': json.dumps(v, ensure_ascii=False),
                    'docs': ['1-estilo/07-paleta-luz-texturas.md#C. Paletas por "clima" (para reaproveitar)'], 'imagens': []})

ordem = {'personagem': 0, 'expressão': 1, 'pose': 2, 'movimento': 3, 'câmera': 4, 'curva': 5, 'cenário': 6, 'efeito': 7, 'paleta': 8, 'cor': 9, 'referência': 10}
tudo = elenco + sorted(itens.values(), key=lambda i: (ordem[i['tipo']], i['codigo'])) + paletas + cores + refs
(CER / 'indice.json').write_text(json.dumps({'gerado_por': rel(pathlib.Path(__file__)), 'total': len(tudo), 'itens': tudo}, ensure_ascii=False, indent=1), encoding='utf-8')

# ---------- 8. página ----------
PAG = """<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Biblioteca visual · cérebro do estilo</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{--ol:#231819;--bg:#F4F2F7;--card:#fff;--mut:#6b6470}
*{box-sizing:border-box}body{margin:0;font:15px/1.4 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ol)}
header{position:sticky;top:0;z-index:2;background:var(--ol);color:#fff;padding:14px 20px;display:flex;gap:14px;flex-wrap:wrap;align-items:center}
header h1{font-size:19px;margin:0 12px 0 0;font-weight:900}
input{flex:1;min-width:220px;padding:9px 12px;border-radius:8px;border:0;font-size:15px}
nav{display:flex;gap:6px;flex-wrap:wrap}nav button{border:1px solid #fff4;background:transparent;color:#fff;padding:6px 10px;border-radius:999px;cursor:pointer;font-size:13px}
nav button.on{background:#fff;color:var(--ol)}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px;padding:18px 20px}
.c{background:var(--card);border-radius:12px;overflow:hidden;box-shadow:0 1px 3px #0002;display:flex;flex-direction:column}
.c .im{background:#EDEAF2;display:flex;align-items:center;justify-content:center;min-height:120px;max-height:260px;overflow:hidden}
.c .im img{width:100%;height:100%;object-fit:contain;max-height:260px;cursor:zoom-in}
.sw{display:flex;height:70px;width:100%}.sw span{flex:1}
.t{padding:10px 12px 12px}.cod{font:700 12px ui-monospace,monospace;background:var(--ol);color:#fff;border-radius:5px;padding:2px 6px}
.tp{font-size:12px;color:var(--mut);margin-left:6px}.n{font-weight:800;margin:6px 0 4px}.d{font-size:13px;color:#423b46}
.dc{margin-top:6px;font-size:12px}.dc a{color:#3557b7}.mo{font:12px ui-monospace,monospace;color:#7a2436}
.mais{display:flex;gap:6px;margin-top:8px}.mais img{height:70px;border-radius:5px;cursor:zoom-in;border:1px solid #0002}
#zoom{position:fixed;inset:0;background:#000c;display:none;align-items:center;justify-content:center;z-index:9}#zoom img{max-width:94vw;max-height:94vh}
</style></head><body>
<header><h1>Biblioteca visual</h1><input id="q" placeholder="Buscar: E04, choque, câmera, noite, Lulu, trincheira…" autofocus><nav id="f"></nav></header>
<main id="g"></main><div id="zoom" onclick="this.style.display='none'"><img></div>
<script>
const D=__DADOS__;
const tipos=['todos',...new Set(D.map(i=>i.tipo))];let ft='todos';
const f=document.getElementById('f'),g=document.getElementById('g'),q=document.getElementById('q');
tipos.forEach(t=>{const b=document.createElement('button');b.textContent=t;b.onclick=()=>{ft=t;[...f.children].forEach(x=>x.classList.toggle('on',x===b));draw()};if(t==='todos')b.classList.add('on');f.appendChild(b)});
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const norm=s=>String(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
function draw(){const k=norm(q.value.trim());g.innerHTML='';
 D.filter(i=>(ft==='todos'||i.tipo===ft)&&(!k||norm([i.codigo,i.nome,i.tipo,i.descricao,i.motor,i.projeto].join(' ')).includes(k))).forEach(i=>{
  const c=document.createElement('div');c.className='c';
  let im='';if(i.hex)im=`<div class="sw"><span style="background:${i.hex}"></span></div>`;
  else if(i.hexes)im=`<div class="sw">${i.hexes.map(h=>`<span style="background:${h}" title="${h}"></span>`).join('')}</div>`;
  else if(i.imagens&&i.imagens.length)im=`<img loading="lazy" src="${esc(i.imagens[0])}" alt="${esc(i.codigo)}">`;
  c.innerHTML=`<div class="im">${im}</div><div class="t"><span class="cod">${esc(i.codigo)}</span><span class="tp">${esc(i.tipo)}</span>
   <div class="n">${esc(i.nome)}</div>${i.motor?`<div class="mo">motor → ${esc(i.motor)}</div>`:''}<div class="d">${esc(i.descricao)}</div>${i.nota_imagem?`<div class="mo" style="color:#6b6470">${esc(i.nota_imagem)}</div>`:''}
   <div class="dc">${(i.docs||[]).map(d=>`<a href="${esc(d.split('#')[0])}">${esc(d)}</a>`).join('<br>')}${i.referencia?`<br><a href="${esc(i.referencia)}">referência: ${esc(i.referencia)}</a>`:''}</div></div>`;
  if(i.imagens&&i.imagens.length>1){const x=document.createElement('div');x.className='mais';x.innerHTML=i.imagens.slice(1).map(s=>`<img loading="lazy" src="${esc(s)}">`).join('');c.querySelector('.t').appendChild(x)}
  c.querySelectorAll('img').forEach(m=>m.onclick=()=>{const z=document.getElementById('zoom');z.querySelector('img').src=m.src;z.style.display='flex'});
  g.appendChild(c)})}
q.oninput=draw;draw();
</script></body></html>"""
(CER / 'biblioteca-visual.html').write_text(PAG.replace('__DADOS__', json.dumps(tudo, ensure_ascii=False)), encoding='utf-8')
cont = {}
for i in tudo:
    cont[i['tipo']] = cont.get(i['tipo'], 0) + 1
print('ok', len(tudo), 'itens', cont)
