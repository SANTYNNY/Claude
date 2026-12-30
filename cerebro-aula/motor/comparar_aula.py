"""Compara um vídeo nosso com o vídeo de referência ORIGINAL do estilo "aula motion".
uso: python3 comparar_aula.py [--edicao grid1|grid2|grid3] <video.mp4> <saida.jpg>
     python3 comparar_aula.py --medir-referencia <video_referencia.mp4> [--edicao grid2]   (só para regravar dados/metricas.json)
Cada edição (ver ../edicoes.md) tem a própria referência original e as próprias faixas. Sem --edicao vale grid1.

Mede ritmo (mudanças visuais por minuto, duração das transições, quadros parados), cor (matiz, saturação, brilho)
e volume (LUFS). Cada medida sai OK ou FORA da faixa tirada da referência. Uma medida FORA bloqueia a entrega.
Gera também uma folha lado a lado: quadros-chave da referência × quadros do vídeo.
"""
import json, os, subprocess, sys
import numpy as np, cv2

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTAS = {'grid1': os.path.join(AQUI, '..', 'referencia'), 'grid2': os.path.join(AQUI, '..', 'grid2', 'referencia'),
          'grid3': os.path.join(AQUI, '..', 'referencia')}  # grid3 = gramática do grid1 com visual sério (../grid3/LEIA-PRIMEIRO.md)
REF = PASTAS['grid1']
MET = os.path.join(REF, 'dados', 'metricas.json')


def usar_edicao(nome):
    global REF, MET, FAIXAS, TOL
    REF = PASTAS[nome]; MET = os.path.join(REF, 'dados', 'metricas.json'); EDICAO[0] = nome
    FAIXAS, TOL = EDICOES[nome]


def medir(video):
    cap = cv2.VideoCapture(video); fps = cap.get(5) or 30; passo = max(1, round(fps / 25))
    prev = None; dif = []; hsv = []; i = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        if i % passo == 0:
            s = cv2.resize(f, (160, 90), interpolation=cv2.INTER_AREA); g = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY).astype(np.float32)
            if prev is not None: dif.append(float(np.mean(np.abs(g - prev))) / 255)
            prev = g
            if (i // passo) % 12 == 0: hsv.append(cv2.cvtColor(s, cv2.COLOR_BGR2HSV).reshape(-1, 3).mean(0))
        i += 1
    dt = passo / fps; d = np.array(dif); dur = len(d) * dt
    ev = []; on = None
    for k, v in enumerate(d):
        if v > .015 and on is None: on = k
        if v <= .015 and on is not None:
            if k - on >= 2: ev.append((on * dt, k * dt))
            on = None
    H = np.array(hsv)
    # matiz média circular (OpenCV: 0–180)
    ang = H[:, 0] * np.pi / 90; mat = (np.degrees(np.arctan2(np.sin(ang).mean(), np.cos(ang).mean())) % 360)
    lufs = None
    try:
        o = subprocess.run(['ffmpeg', '-hide_banner', '-i', video, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        lufs = float(o.rsplit('I:', 1)[1].split('LUFS')[0])
    except Exception:
        pass
    return {
        'mudancas_por_min': round(len(ev) / dur * 60, 1),
        'transicao_mediana_s': round(float(np.median([b - a for a, b in ev])) if ev else 0, 2),
        'intervalo_mediano_s': round(float(np.median(np.diff([a for a, _ in ev]))) if len(ev) > 2 else 0, 2),
        'parado_pct': round(100 * float((d < .002).mean()), 1),
        'matiz_graus': round(float(mat), 1),
        'saturacao': round(float(H[:, 1].mean()), 1),
        'brilho': round(float(H[:, 2].mean()), 1),
        'lufs': lufs,
    }


# faixas aceitas em torno da referência (a referência mede: 28/min, 0,52 s, 1,9 s, 28 % parado)
FAIXAS = {
    'mudancas_por_min': (14, 40), 'transicao_mediana_s': (.2, .8), 'intervalo_mediano_s': (1.0, 4.0), 'parado_pct': (15, 55),
    'matiz_graus': None, 'saturacao': None, 'brilho': None, 'lufs': (-16, -12),
}
# saturação: a média da referência inclui ~20 % de câmera do apresentador (pouco saturada); os quadros só de
# motion da referência medem 195–213. Aula só com áudio não tem esse trecho, por isso a tolerância é maior.
TOL = {'matiz_graus': 25, 'saturacao': 65, 'brilho': 40}
# grid2 (aula escura, acento lima): a referência mede 11,9/min, 0,24 s, 1,68 s, 40 % parado, brilho 49, LUFS -14.
# Menos mudanças que o grid1, mas cada uma mais rápida (chicote); a tela é escura. A saturação e a matiz da referência
# incluem ~35 % de câmera do apresentador (pele): por isso a tolerância de cor é maior; o brilho tem de ficar escuro.
FAIXAS2 = {
    'mudancas_por_min': (8, 26), 'transicao_mediana_s': (.12, .6), 'intervalo_mediano_s': (1.0, 3.5), 'parado_pct': (25, 65),
    'matiz_graus': None, 'saturacao': None, 'brilho': None, 'lufs': (-16, -12),
}
TOL2 = {'matiz_graus': 45, 'saturacao': 55, 'brilho': 22}
# grid3: o ritmo é o do grid1 (mesma referência); a cor é quase só preto/branco com detalhes (saturação e brilho baixos, matiz pouco importa)
TOL3 = {'matiz_graus': 90, 'saturacao': 40, 'brilho': 25}
EDICOES = {'grid1': (FAIXAS, TOL), 'grid2': (FAIXAS2, TOL2), 'grid3': (FAIXAS, TOL3)}
# COR = paleta do curso do usuário (amarelo-laranja, preto, branco; ../paleta-curso.md), pedida em 24/12/2026.
# A gramática (ritmo, transições, movimento) continua medida contra a referência; a cor do grid1 deixou de ser o
# azul da referência, então a matiz/saturação de centro vêm daqui (medidas nas prévias com a paleta nova).
# O grid2 só trocou o acento lima pelo amarelo-laranja: o fundo escuro mantém as medidas da referência.
PALETA = {'grid1': {'matiz_graus': 30.0, 'saturacao': 185.0, 'brilho': 55.0}, 'grid2': {},
          'grid3': {'matiz_graus': 40.0, 'saturacao': 38.0, 'brilho': 38.0}}  # medidas nas prévias do grid3 (30/12/2026)
EDICAO = ['grid1']


def folha(video, saida):
    qs = sorted(f for f in os.listdir(os.path.join(REF, 'quadros-chave')) if f.endswith('.jpg'))
    qs = [qs[round(k * (len(qs) - 1) / 5)] for k in range(6)]
    ref = [cv2.resize(cv2.imread(os.path.join(REF, 'quadros-chave', q)), (480, 270)) for q in qs]
    cap = cv2.VideoCapture(video); n = int(cap.get(7)); nos = []
    for k in range(6):
        cap.set(1, int(n * (k + .5) / 6)); ok, f = cap.read(); nos.append(cv2.resize(f, (480, 270)) if ok else np.zeros((270, 480, 3), np.uint8))
    lin = lambda L, t: cv2.putText(np.hstack(L), t, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 255, 255), 2)
    cv2.imwrite(saida, np.vstack([lin(ref, 'REFERENCIA ORIGINAL'), lin(nos, 'NOSSO VIDEO')]))


if __name__ == '__main__':
    if '--edicao' in sys.argv:
        k = sys.argv.index('--edicao'); usar_edicao(sys.argv[k + 1]); del sys.argv[k:k + 2]
    if sys.argv[1] == '--medir-referencia':
        m = medir(sys.argv[2]); json.dump(m, open(MET, 'w'), indent=1); print(m); sys.exit()
    video, saida = sys.argv[1], sys.argv[2]
    ref = json.load(open(MET)); m = medir(video); fora = 0
    print(f'{"medida":24s} {"ref/paleta":>11s} {"nosso":>9s}  situação')
    for k, v in m.items():
        r = PALETA[EDICAO[0]].get(k, ref.get(k))
        if v is None: print(f'{k:24s} {str(r):>11s} {"—":>9s}  sem áudio'); continue
        if FAIXAS.get(k): lo, hi = FAIXAS[k]
        else: lo, hi = r - TOL[k], r + TOL[k]
        ok = lo <= v <= hi; fora += not ok
        print(f'{k:24s} {str(r):>11s} {v:>9}  {"OK" if ok else "FORA"}  (faixa {lo:g}–{hi:g})')
    folha(video, saida); print('folha lado a lado:', saida)
    print('RESULTADO:', 'OK para entregar' if not fora else f'{fora} medida(s) FORA — corrigir antes de entregar')
