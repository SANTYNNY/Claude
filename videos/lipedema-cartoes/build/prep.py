"""Linha do tempo do vídeo "lipedema-cartoes": o mesmo bruto de lipedema-treino, editado no
formato analisado em analises/07-sindrome-cruzada/ANALISE.md:
apresentador em tela cheia o tempo todo, enquadramento alternando normal/fechado nos jump cuts,
cartões escuros com borda laranja, adesivos inclinados, painel ilustrado, selos de emoji,
legenda pequena com palavra-chave laranja e cartão final escuro.

Usa os mesmos cortes de respiro de lipedema-treino (cortes.json, 3992 quadros).
Saída: timeline.json
"""
import json, re, os, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
END_CARD = 75                     # 2,5 s de cartão final (A7), só música

keep = [tuple(k) for k in json.load(open(f"{HERE}/cortes.json"))]
vid_frames = sum(b - a for a, b in keep)
total = vid_frames + END_CARD

def o2c(t):
    """tempo do bruto -> tempo do cortado (s)"""
    f = t * FPS; acc = 0
    for a, b in keep:
        if f < a: return acc / FPS
        if f <= b: return (acc + f - a) / FPS
        acc += b - a
    return acc / FPS

cut_points, acc = [], 0
for a, b in keep[:-1]:
    acc += b - a; cut_points.append(acc / FPS)

# ---------- palavras ----------
tr = json.load(open(f"{HERE}/transcricao.json"))
W = [(w[0], w[1], w[2].strip()) for s in tr["segs"] for w in s["words"]]
FIX = {"sitomas,": "sintomas,", "imunoreguladores.": "imunorreguladores.", "falha?": "à falha?"}
W = [(a, b, FIX.get(t, t)) for a, b, t in W]

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))

def at(word, after=0.0):
    for a, b, t in W:
        if a >= after - 0.01 and norm(t).startswith(norm(word)): return round(o2c(a), 3)
    raise ValueError(f"palavra não achada: {word} após {after}")

# ---------- legendas: 1 a 3 palavras, uma palavra-chave laranja ----------
STOP = set("""a o e é de do da dos das em no na nos nas um uma uns umas que se por pra para com
sem mais muito bem ela ele isso esse essa esses essas aí ali já não sim mas também então quando
gente você seu sua ser tem ter vai foi são está estamos pode podem como porque senão até cada qual
todos mesmo me aqui algo alguns afinal ainda geralmente realmente provavelmente acredito""".split())
KEY = {"lipedema", "dor", "pesado", "falha", "crônica", "crônicas", "aguda", "inflamação", "proibido"}

caps, grp = [], []
def flush():
    if not grp: return
    words = [g[2].upper().strip(",.?!") for g in grp]
    cand = [i for i, w in enumerate(words) if norm(w) not in {norm(s) for s in STOP}]
    hi = -1
    forced = [i for i in cand if norm(words[i]) in {norm(k) for k in KEY}]
    if forced: hi = forced[0]
    elif cand:
        best = max(cand, key=lambda i: len(words[i]))
        if len(words[best]) >= 5: hi = best
    caps.append(dict(t=round(o2c(grp[0][0]), 3), e=round(o2c(grp[-1][1]), 3), words=words, hi=hi))
BREAK_AT = {131.32, 139.12, 3.06, 27.94, 85.58, 108.58}
for w in W:
    if w[0] >= 144.25: break
    if grp and (round(w[0], 2) in BREAK_AT or w[0] - grp[-1][1] > 0.3 or len(grp) == 3
                or len(" ".join(g[2] for g in grp + [w])) > 20 or re.search(r"[,.?!]$", grp[-1][2])):
        flush(); grp = []
    grp.append(w)
flush()
for i, c in enumerate(caps):
    nxt = caps[i + 1]["t"] if i + 1 < len(caps) else vid_frames / FPS
    c["e"] = round(min(nxt, c["e"] + 0.3), 3)

# ---------- enquadramento: alterna normal/fechado em jump cuts ----------
# metade-ou-mais dos cortes trocam o enquadramento; trechos longos sem corte ganham uma troca
# no começo de frase (corte de câmera "falso", como no vídeo de referência)
sent_starts = [round(o2c(s["words"][0][0]), 3) for s in tr["segs"]]
toggles, last = [], -9
for i, p in enumerate(cut_points):
    if p - last >= 1.2:
        toggles.append(round(p, 3)); last = p
extra = []
for s in sent_starts:
    near = min([abs(s - x) for x in toggles + extra] or [9])
    if near > 2.6 and 1 < s < vid_frames / FPS - 1: extra.append(s)
toggles = sorted(toggles + extra)

# ---------- elementos sobre o vídeo ----------
O = []
def add(kind, t, e, **k): O.append(dict(kind=kind, t=round(t, 3), e=round(e, 3), **k))

# G1 adesivo do gancho (confissão invertida)
add("stk", 0.05, at("isso", 3.8) - 0.1, y=250, rot=-2.5, emoji="🤔",
    lines=[["EXISTE UMA SEQUÊNCIA", "k"], ["QUE MELHORA O LIPEDEMA?", "o"]])
# G2 o que você já ouviu (linhas entram palavra a palavra)
add("card", at("mulheres", 5.5), at("afirmacoes", 13) + 0.5, tag="O QUE VOCÊ JÁ OUVIU",
    title="Mulheres com lipedema precisam de…", rows=[
        [at("especifico", 7.9), "🎯", "treino específico"],
        [at("cargas", 9), "🪶", "só cargas leves"],
        [at("intensidade", 11), "🚫", "nada de alta intensidade"]])
# G1 pergunta
add("stk", at("primeiro", 15.2), at("ele", 17) - 0.05, y=250, rot=2, emoji="🧐",
    lines=[["O QUE É", "k"], ["LIPEDEMA?", "o"]])
# G5 painel ilustrado: a silhueta, construída palavra a palavra
add("panel", at("ele", 17), at("matriz", 30) - 1.0, tag="LIPEDEMA", sub="doença do tecido adiposo", art="body",
    steps=dict(sil=at("ele", 17) + 0.1, cron=at("cronica", 17.5), desp=at("desproporcional", 20.5),
               adip=at("tecido", 22), legs=at("pernas", 24.5), arms=at("bracos", 27.5)))
# G2 o que já se sabe
add("card", at("matriz", 30), at("compreender", 35.6) - 0.1, tag="O QUE JÁ SE SABE", title="Alterações descritas",
    rows=[[at("matriz", 30), "🧬", "matriz extracelular"],
          [at("vasculares", 32.8), "🩸", "mecanismos vasculares"],
          [at("imunologicos", 33.5), "🛡️", "e imunológicos"]])
add("badge", at("compreender", 35.6), at("concreto", 40.5) - 0.3, emoji="🔬", label="AINDA EM ESTUDO")
add("stk", at("concreto", 40.5), at("e", 42.4) + 0.15, y=230, rot=-2, emoji="",
    lines=[["AINDA SEM UMA", "k"], ["DIREÇÃO CONCRETA", "r"]])
# selo promissor
add("badge", at("achados", 45), at("revisao", 47.8) - 0.1, emoji="✨", label="PROMISSOR")
# G3 número grande que troca de valor
add("num", at("revisao", 47.8), at("encontrou", 53.6) - 0.2, tag="A REVISÃO", items=[
    [at("revisao", 47.8), "2026", "revisão sistemática", "publicada agora"],
    [at("6", 51.3), "6", "estudos", "analisados"],
    [at("115", 52.3), "115", "mulheres", "com lipedema"]])
# G4b resultados ✅
add("res", at("positivos", 55), at("modalidades", 59.6) - 0.15, tag="RESULTADOS POSITIVOS", ok=True, rows=[
    [at("dor", 56.2), "menos dor"], [at("qualidade", 56.8), "qualidade de vida"],
    [at("capacidade", 57.8), "capacidade funcional"]])
add("card", at("modalidades", 59.6), at("acredito", 64.8) - 0.4, tag="MODALIDADES ESTUDADAS", title="O que elas treinaram",
    rows=[[at("musculacao", 61), "🏋️", "musculação"], [at("aerobico", 62.5), "🏃", "exercício aeróbico"],
          [at("aquaticas", 63.9), "🏊", "atividades aquáticas"]])
# o medo
add("stk", at("pesado", 67.8), at("irritar", 69.2) - 0.05, y=250, rot=-3, emoji="🏋️",
    lines=[["NÃO PODE", "k"], ["TREINAR PESADO?", "o"]])
add("card", at("irritar", 69.2), at("gente", 72.3) - 0.1, tag="O MEDO", title="Treino pesado…", red=True,
    rows=[[at("irritar", 69.2), "😣", "irrita o tecido adiposo"], [at("inflamacao", 70.9), "🔥", "aumenta a inflamação"]])
add("badge", at("diferenciar", 73), at("durante", 75.8) - 0.1, emoji="☝️", label="DIFERENCIAR")
# G5 painel aguda × crônica
add("panel", at("durante", 75.8), at("inflamatoria", 102.6) - 0.3, tag="DOIS PROCESSOS", sub="exercício × lipedema", art="two",
    steps=dict(l=at("durante", 75.8) + 0.1, aguda=at("aguda", 80.2), musc=at("musculo", 81.3),
               sinal=at("sinalizacoes", 82.4), imuno=at("metabolico", 87.3),
               r=at("quando", 89.7), cron=at("cronicas", 92.1), estr=at("estrutura", 93.3),
               func=at("funcionamento", 94.5), neq=at("diferentes", 98.2)))
add("card", at("inflamatoria", 102.6), at("entao", 108.5) - 0.2, tag="NO EXERCÍCIO", title="Inflamação aguda",
    rows=[[at("significa", 104), "≠", "não significa"], [at("piorar", 107.3), "✅", "piorar a doença"]])
add("stk", at("pesado", 111.6), at("tambem", 113.2) - 0.05, y=240, rot=2.5, emoji="🤨",
    lines=[["ENTÃO PODE TREINAR", "k"], ["PESADO ATÉ A FALHA?", "o"]])
add("badge", at("tambem", 113.2), at("suficiente", 115.6) - 0.15, emoji="✋", label="TAMBÉM NÃO")
add("res", at("suficiente", 115.6), at("todos", 122.4) - 0.2, tag="FALTA EVIDÊNCIA PRA DEFINIR", ok=False, rows=[
    [at("proibido", 118.5), "o que é proibido"], [at("nao", 119.2), "o que é liberado"],
    [at("treinamento", 121.5), "como levar pro treino"]])
# G2b lista numerada
add("steps", at("individualizar", 124.4) - 0.4, at("afinal", 131.2) - 0.3, tag="O CAMINHO", rows=[
    [at("individualizar", 124.4), "Individualizar", "a prescrição"],
    [at("respeitar", 125.7), "Respeitar", "a tolerância"],
    [at("acompanhar", 126.8), "Acompanhar", "os sintomas"],
    [at("progredir", 128.3), "Progredir", "conforme a resposta"]])
add("stk", at("individualizar", 134), at("se", 139) - 0.05, y=240, rot=-2, emoji="",
    lines=[["INDIVIDUALIZAR", "o", at("individualizar", 134)], ["NÃO RESTRINGIR", "k", at("restricao", 138.4)]])
# cartão de referência (só texto, sem imitar a página do artigo)
add("card", at("se", 139), at("manda", 141.8) - 0.15, tag="REFERÊNCIA", title="Revisão sistemática · 2026",
    note="exercício físico em mulheres com lipedema<br>6 estudos · 115 participantes", rows=[])
add("badge", at("manda", 141.8), vid_frames / FPS, emoji="📲", label="MANDA PRA ELA")

endcard = dict(t=vid_frames / FPS, fade=0.4)

tl = dict(fps=FPS, frames=total, vid_frames=vid_frames, toggles=toggles, overlays=O, captions=caps, endcard=endcard)
json.dump(tl, open(f"{HERE}/timeline.json", "w"), ensure_ascii=False, indent=1)
cover = sum(min(o["e"], vid_frames / FPS) - o["t"] for o in O) / (vid_frames / FPS)
print(f"quadros {total} ({vid_frames} de vídeo) | cortes {len(cut_points)} | trocas de enquadramento {len(toggles)}"
      f" | elementos {len(O)} | cobertura {cover:.0%} | legendas {len(caps)}")
for a, b in zip(O, O[1:]):
    if b["t"] < a["e"]: print("  sobreposição:", a["kind"], a.get("tag"), a["e"], "->", b["kind"], b.get("tag"), b["t"])
