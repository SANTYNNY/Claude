"""Monta a linha do tempo do vídeo "lipedema-treino" no formato analisado em
analises/06-agachamento-polia/ANALISE.md (apresentador + painéis de gráfico).

Saídas (nesta pasta):
  cortes.json     trechos do bruto que ficam (respiros cortados)
  timeline.json   cenas, elementos dos gráficos e legendas, já no tempo do vídeo cortado
"""
import json, re, os, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30

# ---------- 1. cortes: tira respiros, deixa 0,12 s por pausa ----------
gaps = json.load(open(f"{HERE}/pausas.json"))
DUR = 144.366
END = 144.25          # corta o resto depois de "também."
KEEP_GAP = 0.12
keep, cur = [], 0.0
for a, b in gaps:
    if b - a < 0.18 or a >= END: continue
    keep.append((cur, a + KEEP_GAP / 2)); cur = b - KEEP_GAP / 2
keep.append((cur, END))
# quantiza em quadros
keep = [(round(a * FPS), round(b * FPS)) for a, b in keep]
keep = [(a, b) for a, b in keep if b > a]
json.dump(keep, open(f"{HERE}/cortes.json", "w"))
total = sum(b - a for a, b in keep)

def o2c(t):
    """tempo do bruto -> tempo do cortado (s)"""
    f = t * FPS; acc = 0
    for a, b in keep:
        if f < a: return acc / FPS
        if f <= b: return (acc + f - a) / FPS
        acc += b - a
    return acc / FPS

cut_points = []      # tempos (cortado) onde há jump cut
acc = 0
for a, b in keep[:-1]:
    acc += b - a; cut_points.append(acc / FPS)

# ---------- 2. palavras ----------
tr = json.load(open(f"{HERE}/transcricao.json"))
W = [(w[0], w[1], w[2].strip()) for s in tr["segs"] for w in s["words"]]
FIX = {"sitomas,": "sintomas,", "imunoreguladores.": "imunorreguladores.", "falha?": "à falha?"}
W = [(a, b, FIX.get(t, t)) for a, b, t in W]

def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))

def at(word, after=0.0):
    """tempo (cortado) em que a palavra é dita, primeira ocorrência após `after` (bruto)"""
    for a, b, t in W:
        if a >= after - 0.01 and norm(t).startswith(norm(word)): return round(o2c(a), 3)
    raise ValueError(f"palavra não achada: {word} após {after}")

# ---------- 3. legendas: 1 a 3 palavras ----------
caps, grp = [], []
def flush():
    if grp: caps.append(dict(t=round(o2c(grp[0][0]), 3), e=round(o2c(grp[-1][1]), 3), text=" ".join(g[2] for g in grp).upper().strip(",.?!")))
BREAK_AT = {131.32, 139.12, 3.06, 27.94, 85.58, 108.58}   # começos de frase sem pontuação na transcrição
for i, w in enumerate(W):
    if grp and (round(w[0], 2) in BREAK_AT or w[0] - grp[-1][1] > 0.3 or len(grp) == 3 or len(" ".join(g[2] for g in grp + [w])) > 20 or re.search(r"[,.?!]$", grp[-1][2])):
        flush(); grp = []
    grp.append(w)
flush()
for i, c in enumerate(caps):
    nxt = caps[i + 1]["t"] if i + 1 < len(caps) else total / FPS
    c["e"] = round(min(nxt, c["e"] + 0.35), 3)
    c["text"] = c["text"].replace("LIPEDEMA", "LIPEDEMA")

# ---------- 4. cenas ----------
# lay: A apresentador cheio | B dividido (gráfico 0-900, vídeo 900-1920) | C gráfico cheio
# enter: T1 fusão pelo branco | T2 empurrão vertical | T3 empurrão horizontal | T4 fusão curta
def E(type, t, **k): return dict(type=type, t=t, **k)
S = []
def scene(lay, t0, enter, els=(), title=None, sub=None, header=None):
    S.append(dict(lay=lay, t0=t0, enter=enter, title=title, sub=sub, header=header, els=list(els)))

# 1. Gancho (A)
scene("A", 0.0, None, [
    E("hook", 0.15, text="TREINO ESPECÍFICO<br>PRA LIPEDEMA?", emoji="🤔", y=300),
    E("pill", at("lipedema", 2), text="SERÁ MESMO?", color="red", x=540, y=500, big=True),
])
# 2. O que você já ouviu (B)
scene("B", at("mulheres", 5.5), "T3", [
    E("card", at("treino", 7.5), icon="🎯", text="treino específico", x=90, y=230, w=900),
    E("card", at("cargas", 9), icon="🪶", text="só cargas leves", x=90, y=330, w=900),
    E("card", at("intensidade", 11), icon="🚫", text="nada de alta intensidade", x=90, y=430, w=900),
    E("pill", at("intensidade", 11) + 0.5, text="mito ou verdade?", color="gray", x=540, y=560),
], title="O QUE VOCÊ JÁ OUVIU", sub="sobre treino e lipedema")
# 3. Apresentador (A)
scene("A", at("e", 11.8), "T2", [
    E("tag", at("primeiro", 15), text="O QUE É<br>LIPEDEMA?"),
])
# 4. O que é lipedema (C)
scene("C", at("ele", 17), "T1", [
    E("pill", at("cronica", 17.5), text="doença crônica", color="navy", x=540, y=250),
    E("figure", 17.25, x=540, y=330),
    E("pill", at("desproporcional", 20.5), text="gordura distribuída de forma desproporcional", color="red", x=540, y=1150),
    E("glow", at("pernas", 24), x=505, y=835, r=62), E("glow", at("pernas", 24) + 0.12, x=575, y=835, r=62),
    E("label", at("pernas", 24) + 0.2, text="pernas", x=740, y=835, color="red"),
    E("glow", at("bracos", 27), x=470, y=570, r=50), E("glow", at("bracos", 27) + 0.12, x=610, y=570, r=50),
    E("label", at("bracos", 27) + 0.2, text="braços", x=780, y=570, color="red"),
], title="O QUE É LIPEDEMA", sub="doença crônica do tecido adiposo")
# 5. O que muda no corpo (B)
scene("B", at("mas", 27.9), "T2", [
    E("card", at("tecido", 28.5), icon="🔺", text="tecido adiposo", x=60, y=220, w=465),
    E("card", at("matriz", 30), icon="🧬", text="matriz extracelular", x=555, y=220, w=465),
    E("card", at("vasculares", 32.8), icon="🩸", text="vascular", x=60, y=320, w=465),
    E("card", at("imunologicos", 33.5), icon="🛡️", text="imunológico", x=555, y=320, w=465),
    E("pill", at("compreender", 35.5), text="🔬 ainda em estudo", color="gray", x=540, y=460),
    E("note", at("concreto", 40), text="ainda sem uma direção concreta de tratamento", x=540, y=540),
], title="O QUE MUDA NO CORPO", sub="alterações já descritas")
# 6. Apresentador (A)
scene("A", at("e", 42.4), "T3", [
    E("emoji", at("promissores", 46.5), char="✨"),
])
# 7. Revisão sistemática (C)
scene("C", at("a", 47.5), "T1", [
    E("pill", at("2026", 49.5), text="publicada em 2026", color="navy", x=540, y=250),
    E("bignum", at("6", 51.3), value=6, label="estudos", x=300, y=330),
    E("bignum", at("115", 52.3), value=115, label="mulheres com lipedema", x=780, y=330),
    E("pill", at("positivos", 55), text="resultados positivos", color="green", x=540, y=640),
    E("check", at("dor", 56), text="menos dor", x=190, y=730, w=700),
    E("check", at("qualidade", 56.8), text="qualidade de vida", x=190, y=830, w=700),
    E("check", at("capacidade", 57.8), text="capacidade funcional", x=190, y=930, w=700),
], title="REVISÃO SISTEMÁTICA", sub="o que a ciência já encontrou")
# 8. Modalidades (C, fusão curta)
scene("C", at("modalidades", 59.5), "T4", [
    E("big", at("musculacao", 61), n="🏋️", text="Musculação", sub="treino de força", x=60, y=250),
    E("big", at("aerobico", 62.5), n="🏃", text="Exercício aeróbico", sub="caminhada, bike, corrida", x=60, y=430),
    E("big", at("aquaticas", 63.8), n="🏊", text="Atividades aquáticas", sub="hidroginástica, natação", x=60, y=610),
], title="MODALIDADES ESTUDADAS", sub="na revisão")
# 9. Apresentador (A)
scene("A", at("acredito", 64.8), "T2", [])
# 10. O medo (B)
scene("B", at("nao", 67.4), "T3", [
    E("card", at("pesado", 68), icon="🏋️", text="treino pesado", x=240, y=200, w=600),
    E("arrow", at("irritar", 69.2) - 0.15, x=540, y=290, len=60, dir="down", color="red"),
    E("card", at("irritar", 69.2), icon="😣", text="irrita o tecido adiposo", x=240, y=370, w=600),
    E("arrow", at("inflamacao", 70.9) - 0.15, x=540, y=460, len=60, dir="down", color="red"),
    E("card", at("inflamacao", 70.9), icon="🔥", text="mais inflamação", x=240, y=540, w=600),
    E("pill", at("inflamacao", 70.9) + 0.6, text="será?", color="red", x=540, y=680),
], title="O MEDO", sub="o que muita gente acha")
# 11. Apresentador (A)
scene("A", at("a", 72.3), "T2", [
    E("emoji", at("diferenciar", 73), char="☝️"),
])
# 12. Dois processos (C)
scene("C", at("durante", 75.8), "T3", [
    E("panelcard", 76.1, x=40, y=210, w=480, h=560, head="💪 EXERCÍCIO"),
    E("pill", at("aguda", 80.2), text="inflamação AGUDA", color="red", x=280, y=330),
    E("line", at("musculo", 81.3), text="no músculo", x=280, y=430),
    E("line", at("sinalizacoes", 82.4), text="sinalização celular", x=280, y=510),
    E("line", at("metabolico", 87.3), text="efeito metabólico", x=280, y=590),
    E("line", at("imunorreguladores", 88), text="e imunorregulador", x=280, y=650),
    E("panelcard", at("quando", 89.7), x=560, y=210, w=480, h=560, head="🧈 LIPEDEMA"),
    E("pill", at("cronicas", 92), text="alteração CRÔNICA", color="navy", x=800, y=330),
    E("line", at("estrutura", 93.3), text="estrutura do", x=800, y=430),
    E("line", at("estrutura", 93.3) + 0.15, text="tecido adiposo", x=800, y=490),
    E("line", at("funcionamento", 94.5), text="funcionamento", x=800, y=570),
    E("line", at("funcionamento", 94.5) + 0.15, text="do tecido", x=800, y=630),
], title="DOIS PROCESSOS", sub="exercício × lipedema")
# 13. Contextos diferentes (B)
scene("B", at("entao", 96.4), "T2", [
    E("pill", at("diferentes", 98.2), text="AGUDA", color="red", x=330, y=250, big=True),
    E("neq", at("diferentes", 98.2) + 0.2, x=540, y=250),
    E("pill", at("diferentes", 98.2) + 0.4, text="CRÔNICA", color="navy", x=750, y=250, big=True),
    E("card", at("inflamatoria", 102.5), icon="⚡", text="inflamação aguda no treino", x=140, y=380, w=800),
    E("arrow", at("piorar", 107.2) - 0.2, x=540, y=470, len=55, dir="down", color="green"),
    E("pill", at("piorar", 107.2), text="✅ não piora a doença", color="green", x=540, y=590, big=True),
], title="CONTEXTOS DIFERENTES", sub="não dá pra misturar as duas coisas")
# 14. Apresentador (A)
scene("A", at("entao", 108.5), "T2", [
    E("emoji", at("pesado", 111.5), char="🤨", until=at("tambem", 113.2)),
    E("emoji", at("tambem", 113.2), char="✋"),
])
# 15. Falta evidência (B)
scene("B", at("nao", 114.6), "T3", [
    E("pill", at("suficiente", 115.5), text="evidência insuficiente", color="gray", x=540, y=210),
    E("card", at("proibido", 118.5), icon="🚫", text="o que é proibido", x=140, y=290, w=800),
    E("card", at("nao", 119.2), icon="🟢", text="o que é liberado", x=140, y=390, w=800),
    E("card", at("treinamento", 121.5), icon="🏋️", text="como levar pro treino", x=140, y=490, w=800),
], title="FALTA EVIDÊNCIA", sub="pra criar regras fixas")
# 16. O caminho (B, lista numerada)
scene("B", at("todos", 122.4), "T4", [
    E("big", at("individualizar", 124.4), n="1", text="Individualizar", sub="a prescrição", x=60, y=180, compact=True),
    E("big", at("respeitar", 125.7), n="2", text="Respeitar", sub="a tolerância", x=60, y=355, compact=True),
    E("big", at("acompanhar", 126.8), n="3", text="Acompanhar", sub="os sintomas", x=60, y=530, compact=True),
    E("big", at("progredir", 128.3), n="4", text="Progredir", sub="conforme a resposta", x=60, y=705, compact=True),
], header="O CAMINHO", title=None, sub=None)
# 17. Veredito (C)
scene("C", at("afinal", 131.2), "T1", [
    E("pill", 0, text="lipedema", color="navy", x=540, y=300, big=True),
    E("note", at("exige", 134), text="é uma condição que exige:", x=540, y=410),
    E("check", at("individualizar", 134.3), text="individualizar", x=190, y=470, w=700),
    E("cross", at("restricao", 138.4), text="restrição", x=190, y=570, w=700),
], title="VEREDITO", sub="de modo geral")
# 18. Chamada final (A)
scene("A", at("se", 139.1), "T3", [
    E("emoji", at("manda", 141.8), char="📲"),
])

for i, s in enumerate(S):
    s["t1"] = S[i + 1]["t0"] if i + 1 < len(S) else total / FPS
    for e in s["els"]:
        if e["t"] == 0: e["t"] = s["t0"] + 0.4
        e["t"] = round(e["t"], 3)

# jump cuts dentro das cenas A ganham zoom alternado (esconde o corte)
for s in S:
    if s["lay"] != "A": continue
    pts = [p for p in cut_points if s["t0"] + 0.5 < p < s["t1"] - 0.3]
    s["zooms"] = [round(p, 3) for i, p in enumerate(pts) if i % 2 == 0][:]

json.dump(dict(fps=FPS, frames=total, scenes=S, captions=caps), open(f"{HERE}/timeline.json", "w"), ensure_ascii=False, indent=1)
print("quadros", total, "duração", round(total / FPS, 2), "s | trechos", len(keep), "| cenas", len(S), "| legendas", len(caps))
for s in S: print(s["lay"], round(s["t0"], 2), round(s["t1"], 2), s["enter"], s["title"] or s["header"] or "")
