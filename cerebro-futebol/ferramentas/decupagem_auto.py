# Gera a decupagem plano a plano (todos os planos) juntando: cortes, câmera, cor, flash, eventos de som, fala e apresentador/inserção.
# Uso: python3 decupagem_auto.py <pasta_dados> <pasta_saida> <nome_video>
import json, sys, os
D, O, v = sys.argv[1], sys.argv[2], sys.argv[3]
T = json.load(open(f'{D}/{v}_trechos.json'))
A = json.load(open(f'{D}/{v}_audio.json'))
S = json.load(open(f'{D}/{v}_transcricao.json'))
P = f'{D}/{v}_apresentador_x_insercoes.json'
blocos = json.load(open(P))['blocos'] if os.path.exists(P) else None
pal = [w for s in S for w in s['palavras']]
ev = A['eventos']
fl = T.get('flashes_brancos_t', [])
def mmss(t): return f"{int(t//60)}:{t%60:05.2f}"
def tela(a, b):
    if blocos is None: return ''
    m = (a + b) / 2
    for k, ini, d in blocos:
        if ini <= m < ini + d: return 'APRES' if k == 1 else 'inserção'
    return ''
L = [f"# Decupagem automática plano a plano · {v}\n",
     f"Gerada por `ferramentas/decupagem_auto.py`. {T['quadros']} quadros a {T['fps']} q/s, {len(T['trechos'])} planos, {T['cortes_por_min']} cortes/min, plano mediano {T['plano_mediano_s']} s.\n",
     "Colunas: **tela** = apresentador ou inserção (só vídeos longos); **câmera** = estimativa automática do movimento da imagem (zoom/pan/tremor; em telas com muito movimento interno o tremor sai alto); **cor** = cor dominante e sua fatia; **som** = W whoosh, I impacto grave; **F** = flash branco no plano; **fala** = palavras ditas durante o plano.\n",
     "Leia junto com a decupagem comentada (`<video>.md`), que diz O QUE aparece em cada trecho e cita os códigos.\n",
     "| # | início | dur (s) | tela | câmera | cor | som | F | fala |", "|---|---|---|---|---|---|---|---|---|"]
for t in T['trechos']:
    a, b = t['t_ini'], t['t_fim'] + 1 / T['fps']
    som = ''.join('W' if e[1].startswith('whoosh') else 'I' for e in ev if a - 0.05 <= e[0] < b)
    f = 'F' if any(a <= x < b for x in fl) else ''
    fala = ' '.join(w[2] for w in pal if a <= w[0] < b).replace('|', '/')
    cor = f"{t['paleta'][0][0]} {int(t['paleta'][0][1]*100)}%" if t.get('paleta') else ''
    cam = t.get('camera', '').replace('agitação alta (shake ou muito movimento na imagem)', 'agitação alta').replace(' (câmera na mão/transmissão)', '')
    L.append(f"| {t['trecho']} | {mmss(t['t_ini'])} | {t['dur_s']} | {tela(a,b)} | {cam} | {cor} | {som} | {f} | {fala} |")
open(f'{O}/{v}_planos.md', 'w').write('\n'.join(L) + '\n')
print(v, len(T['trechos']))
