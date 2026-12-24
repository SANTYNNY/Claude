"""Extrai os quadros dos trechos de vídeo do usuário (cerebro-aula/videos-usuario/<canal>/*.mp4)
para videos-usuario/_quadros/<canal>/<nome>/001.jpg… (15 q/s, 960x540; nome terminado em -v = vertical 540x960), usados pelo motor quando a
cena tem {video:'videos-usuario/<canal>/<nome>.mp4'}. Só extrai o que falta. A pasta _quadros fica fora do git.
uso: python3 clipe_quadros.py
"""
import glob, os, subprocess
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos-usuario')
for v in sorted(glob.glob(os.path.join(RAIZ, '*', '*.mp4'))):
    canal, nome = os.path.basename(os.path.dirname(v)), os.path.splitext(os.path.basename(v))[0]
    out = os.path.join(RAIZ, '_quadros', canal, nome)
    if os.path.exists(os.path.join(out, '090.jpg')):
        continue
    os.makedirs(out, exist_ok=True)
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', v, '-vf', 'fps=15,scale=' + ('540:960' if nome.endswith('-v') else '960:540'), '-frames:v', '90', '-q:v', '4', os.path.join(out, '%03d.jpg')])
    print('quadros:', canal, nome)
