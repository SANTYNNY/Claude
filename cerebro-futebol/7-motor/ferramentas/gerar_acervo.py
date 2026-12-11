"""Gera o índice do acervo (6-acervo/acervo.json) e as folhas de contato (6-acervo/folhas/*.jpg).
Rode sempre depois de guardar algo novo:  python3 cerebro-futebol/7-motor/ferramentas/gerar_acervo.py"""
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '6-acervo')
A = os.path.abspath(A)
IMGS = ('.png', '.jpg', '.jpeg', '.webp')
VIDS = ('.mp4', '.mov', '.webm')
itens = []
for raiz, _, arqs in os.walk(A):
    if '/folhas' in raiz: continue
    for a in sorted(arqs):
        p = os.path.join(raiz, a); rel = os.path.relpath(p, A); partes = rel.split(os.sep)
        ext = os.path.splitext(a)[1].lower()
        if ext not in IMGS + VIDS + ('.txt', '.srt', '.md', '.mp3', '.wav'): continue
        it = {'arquivo': rel, 'categoria': partes[0], 'nome': os.path.splitext(a)[0], 'kb': os.path.getsize(p) // 1024}
        if partes[0] == 'pessoas': it['pessoa'] = partes[1]; it['tipo'] = partes[2]   # fotos | png
        if partes[0] in ('capas', 'roteiros'): it['projeto'] = partes[1]
        if ext in IMGS:
            try:
                im = Image.open(p); it['dim'] = list(im.size); it['transparente'] = im.mode in ('RGBA', 'LA') and im.getextrema()[-1][0] < 255
            except Exception: pass
        if ext in VIDS:
            r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', p], capture_output=True, text=True)
            try:
                j = json.loads(r.stdout); s = j['streams'][0]; it['dim'] = [s['width'], s['height']]; it['seg'] = round(float(j['format']['duration']), 1)
            except Exception: pass
        itens.append(it)
json.dump({'total': len(itens), 'itens': itens}, open(os.path.join(A, 'acervo.json'), 'w'), ensure_ascii=False, indent=1)

# folhas de contato por grupo
os.makedirs(os.path.join(A, 'folhas'), exist_ok=True)
fnt = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', 15) if os.path.exists('/usr/share/fonts/opentype/inter/Inter-Black.otf') else ImageFont.load_default()
def miniatura(it):
    p = os.path.join(A, it['arquivo'])
    if p.lower().endswith(VIDS):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '1', '-i', p, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
        import io; im = Image.open(io.BytesIO(r.stdout)) if r.stdout else Image.new('RGB', (10, 10))
    else: im = Image.open(p)
    im = im.convert('RGBA'); im.thumbnail((230, 170))
    cel = Image.new('RGB', (240, 205), (70, 70, 74)); cel.paste(im, ((240 - im.width) // 2, (175 - im.height) // 2), im)
    ImageDraw.Draw(cel).text((5, 180), it['nome'][:30], font=fnt, fill=(255, 255, 255))
    return cel
grupos = {}
for it in itens:
    if not it['arquivo'].lower().endswith(IMGS + VIDS): continue
    g = it['categoria'] if it['categoria'] != 'pessoas' else 'pessoas_' + it['tipo']
    grupos.setdefault(g, []).append(it)
for g, lst in grupos.items():
    cols = 8; linhas = (len(lst) + cols - 1) // cols
    folha = Image.new('RGB', (240 * cols, 205 * linhas), (40, 40, 44))
    for i, it in enumerate(lst): folha.paste(miniatura(it), (240 * (i % cols), 205 * (i // cols)))
    folha.save(os.path.join(A, 'folhas', g + '.jpg'), quality=82)
print(len(itens), 'itens;', ', '.join(f'{g}: {len(l)}' for g, l in grupos.items()))
