"""Recorta as poses das folhas (fundo branco ou transparente) em PNG com alfa."""
import cv2, numpy as np, sys, os
def recorta(path, outdir, min_area=20000):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    alfa = im.ndim == 3 and im.shape[2] == 4 and im[:,:,3].min() < 50
    if alfa:
        fg = (im[:,:,3] > 40).astype(np.uint8)
        rgb = im[:,:,:3]
    else:
        rgb = im[:,:,:3]
        f = rgb.astype(int)
        bgc = (f.min(2) > 188) & ((f.max(2) - f.min(2)) < 22)
        n, lab = cv2.connectedComponents(bgc.astype(np.uint8))
        borda = set(np.unique(np.r_[lab[0], lab[-1], lab[:,0], lab[:,-1]]))
        bg = np.isin(lab, [b for b in borda if b != 0] if 0 not in borda or True else [])
        bg &= bgc
        fg = (~bg).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
    # junta partes próximas (dedos, ondinhas) ao corpo
    k = 7 if alfa else 25  # na folha transparente as legendas ficam perto dos pés
    big = cv2.dilate(fg, np.ones((k,k),np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(big)
    outs = []
    for i in range(1, n):
        x,y,w,h,a = st[i]
        if a < min_area or h < 150: continue
        m = (lab == i) & (fg > 0)
        ys, xs = np.where(m)
        x0,x1,y0,y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1
        a8 = (m[y0:y1,x0:x1]*255).astype(np.uint8)
        a8 = cv2.GaussianBlur(a8,(3,3),0)
        crop = np.dstack([rgb[y0:y1,x0:x1], a8])
        outs.append(((y0+y1)//2, (x0+x1)//2, crop, (x0,y0)))
    # ordena por linha e depois coluna
    outs.sort(key=lambda o: (o[0]//300, o[1]))
    base = os.path.splitext(os.path.basename(path))[0]
    res=[]
    for k,(cy,cx,crop,org) in enumerate(outs):
        fn = os.path.join(outdir, f"{base}_{k:02d}.png"); cv2.imwrite(fn, crop); res.append((fn,crop.shape,org))
    return res
if __name__ == "__main__":
    for p in sys.argv[2:]:
        for r in recorta(p, sys.argv[1]): print(r)
