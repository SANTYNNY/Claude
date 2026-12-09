"""Lê TODOS os quadros de um vídeo longo (16:9) e mede cada um.
Uso: python3 -I analisar_episodio.py <video.mp4> <pasta_saida>
Saída: metricas_por_quadro.csv, planos.json, key/ (3 quadros por plano), sheets/ (1 quadro a cada 15)."""
import cv2, numpy as np, json, sys, os, csv
src, out = sys.argv[1], sys.argv[2]
for d in ("key", "sheets", "planos"): os.makedirs(f"{out}/{d}", exist_ok=True)
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
W, H = 320, 180
win = cv2.createHanningWindow((W, H), cv2.CV_32F)
rows = []; prev = None; prevh = None; prevf = None; thumbs = {}; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    s = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY); gf = g.astype(np.float32)
    hsv = cv2.cvtColor(s, cv2.COLOR_BGR2HSV)
    h = cv2.calcHist([hsv], [0, 1], None, [30, 16], [0, 180, 0, 256]); cv2.normalize(h, h)
    edges = cv2.Canny(g, 60, 160)
    dark = (hsv[..., 2] < 45)
    r = dict(f=i, t=round(i / fps, 3), bright=round(float(g.mean()), 2), sat=round(float(hsv[..., 1].mean()), 2),
             hue=round(float(np.median(hsv[..., 0][hsv[..., 1] > 60])) * 2 if (hsv[..., 1] > 60).any() else -1, 1),
             edge=round(float(edges.mean() / 255), 4), dark=round(float(dark.mean()), 4),
             diff=0.0, hist=0.0, tx=0.0, ty=0.0, resp=0.0, held=0)
    if prev is not None:
        d = np.abs(gf - prev)
        r["diff"] = round(float(d.mean()), 3)
        r["hist"] = round(float(cv2.compareHist(prevh, h, cv2.HISTCMP_BHATTACHARYYA)), 4)
        r["held"] = int(r["diff"] < 0.35)  # quadro repetido (animação em 2 ou em 3)
        (tx, ty), resp = cv2.phaseCorrelate(prev, gf, win)
        r["tx"], r["ty"], r["resp"] = round(tx * 4, 2), round(ty * 4, 2), round(resp, 3)  # em px de 1280
    rows.append(r)
    if i % 15 == 0: thumbs[i] = cv2.resize(f, (256, 144), interpolation=cv2.INTER_AREA)
    prev = gf; prevh = h; i += 1
cap.release(); n = i
with open(f"{out}/metricas_por_quadro.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# cortes
cuts = [0]
for r in rows[1:]:
    if (r["hist"] > 0.33 and r["diff"] > 6) or r["diff"] > 35:
        if r["f"] - cuts[-1] >= 4: cuts.append(r["f"])
bounds = list(zip(cuts, cuts[1:] + [n]))
need = {}
for k, (a, b) in enumerate(bounds):
    for tag, fr in (("a", a), ("m", (a + b) // 2), ("z", b - 1)): need[fr] = need.get(fr, []) + [(k, tag)]
cap = cv2.VideoCapture(src); j = 0; full = {}
while True:
    ok, f = cap.read()
    if not ok: break
    if j in need:
        sm = cv2.resize(f, (640, 360), interpolation=cv2.INTER_AREA); full[j] = sm
        for k, tag in need[j]: cv2.imwrite(f"{out}/key/p{k:03d}_{tag}_f{j:05d}.jpg", sm, [cv2.IMWRITE_JPEG_QUALITY, 82])
    j += 1
from sklearn.cluster import KMeans
planos = []
for k, (a, b) in enumerate(bounds):
    seg = rows[a + 1:b]
    mid = full[(a + b) // 2]
    px = cv2.resize(mid, (160, 90)).reshape(-1, 3).astype(float)
    km = KMeans(6, n_init=3, random_state=0).fit(px); cnt = np.bincount(km.labels_, minlength=6); o = np.argsort(-cnt)
    pal = [["#%02x%02x%02x" % tuple(int(c) for c in km.cluster_centers_[x][::-1]), round(cnt[x] / len(px), 3)] for x in o]
    good = [x for x in seg if x["resp"] > 0.15]
    held = [x["held"] for x in seg]
    planos.append(dict(plano=k, ini=a, fim=b - 1, t0=round(a / fps, 2), t1=round(b / fps, 2), dur=round((b - a) / fps, 2),
        pan_x=round(sum(x["tx"] for x in good), 1), pan_y=round(sum(x["ty"] for x in good), 1),
        mov_medio=round(float(np.mean([x["diff"] for x in seg])) if seg else 0, 2),
        repetidos=round(float(np.mean(held)) if held else 0, 3),
        brilho=round(float(np.mean([x["bright"] for x in rows[a:b]])), 1), sat=round(float(np.mean([x["sat"] for x in rows[a:b]])), 1),
        paleta=pal))
json.dump(dict(fps=fps, quadros=n, planos=planos), open(f"{out}/planos.json", "w"), ensure_ascii=False, indent=1)
# folhas por plano: 10 planos por folha, 3 quadros cada (início, meio, fim)
for si in range(0, len(bounds), 10):
    grid = np.full((10 * 196, 3 * 330 + 120, 3), 20, np.uint8)
    for idx, k in enumerate(range(si, min(si + 10, len(bounds)))):
        a, b = bounds[k]; y = idx * 196
        cv2.putText(grid, f"P{k:03d}", (4, y + 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(grid, f"{a/fps:.1f}s", (4, y + 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        cv2.putText(grid, f"{(b-a)/fps:.1f}s dur", (4, y + 115), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)
        for c, fr in enumerate((a, (a + b) // 2, b - 1)):
            grid[y + 4:y + 190, 120 + c * 330:120 + c * 330 + 330] = cv2.resize(full[fr], (330, 186))
    cv2.imwrite(f"{out}/planos/folha_{si//10:03d}.jpg", grid, [cv2.IMWRITE_JPEG_QUALITY, 78])
# folhas de contato contínuas: 1 quadro a cada 15 (2 por segundo), 6x6
keys = sorted(thumbs)
for si in range(0, len(keys), 36):
    grid = np.full((6 * 164, 6 * 256, 3), 20, np.uint8)
    for idx, fr in enumerate(keys[si:si + 36]):
        y, x = divmod(idx, 6)
        grid[y * 164 + 20:y * 164 + 164, x * 256:(x + 1) * 256] = thumbs[fr]
        cv2.putText(grid, f"f{fr} {fr/fps:.1f}s", (x * 256 + 3, y * 164 + 15), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
    cv2.imwrite(f"{out}/sheets/folha_{si//36:03d}.jpg", grid, [cv2.IMWRITE_JPEG_QUALITY, 72])
print(n, "quadros", len(planos), "planos", fps, "fps")
