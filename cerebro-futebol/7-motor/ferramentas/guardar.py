"""Guarda um arquivo no acervo, na pasta certa, e atualiza o índice.
Uso:
  python3 guardar.py foto   <arquivo> <pessoa> [nome]      -> 6-acervo/pessoas/<pessoa>/fotos/
  python3 guardar.py png    <arquivo> <pessoa> [nome]      -> 6-acervo/pessoas/<pessoa>/png/   (recorte sem fundo)
  python3 guardar.py escudo <arquivo> <clube>              -> 6-acervo/escudos/<clube>.<ext>
  python3 guardar.py logo   <arquivo> <marca>  [nome]      -> 6-acervo/logos/<marca>/
  python3 guardar.py objeto <arquivo> <nome>               -> 6-acervo/objetos/
  python3 guardar.py animacao <arquivo> <nome>             -> 6-acervo/animacoes/
  python3 guardar.py capa   <arquivo> <projeto> [nome]     -> 6-acervo/capas/<projeto>/
  python3 guardar.py roteiro <arquivo> <projeto> [nome]    -> 6-acervo/roteiros/<projeto>/
Vídeos de ilustração (lances, entrevistas de outros canais) não se guardam. Nossas animações vão em animacoes/; nossos vídeos prontos ficam no projeto (saida/).
Nomes: minúsculas, sem acento, palavras com hífen (ex.: vinicius-junior, real-madrid)."""
import os, sys, shutil, subprocess, unicodedata, re
A = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '6-acervo'))
def slug(s): s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower(); return re.sub(r'[^a-z0-9_.-]+', '-', s).strip('-')
tipo, arq = sys.argv[1], sys.argv[2]; extra = [a for a in sys.argv[3:] if not a.startswith('--')]
ext = os.path.splitext(arq)[1].lower(); base = slug(os.path.splitext(os.path.basename(arq))[0])
dest = {
 'foto': lambda: f'pessoas/{slug(extra[0])}/fotos/{slug(extra[1]) if len(extra) > 1 else base}{ext}',
 'png': lambda: f'pessoas/{slug(extra[0])}/png/{slug(extra[1]) if len(extra) > 1 else base}.png',
 'escudo': lambda: f'escudos/{slug(extra[0])}{ext}',
 'logo': lambda: f'logos/{slug(extra[0])}/{slug(extra[1]) if len(extra) > 1 else base}{ext}',
 'objeto': lambda: f'objetos/{slug(extra[0])}{ext}',
 'animacao': lambda: f'animacoes/{slug(extra[0])}{ext}',
 'capa': lambda: f'capas/{slug(extra[0])}/{slug(extra[1]) if len(extra) > 1 else base}{ext}',
 'roteiro': lambda: f'roteiros/{slug(extra[0])}/{slug(extra[1]) if len(extra) > 1 else base}{ext}',
}[tipo]()
d = os.path.join(A, dest); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(arq, d); print('guardado:', dest)
if '--sem-indice' not in sys.argv:
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gerar_acervo.py')])
