"""Monta o vídeo final da aula: render das cenas + mixagem + junção.
uso: python3 montar.py <videos/proj/roteiro.js> [fps=30] [workers=4]
saída: videos/<proj>/<proj>.mp4  (1920x1080, H.264, AAC 192k, -14 LUFS)
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
rot = os.path.abspath(sys.argv[1]); fps = sys.argv[2] if len(sys.argv) > 2 else '30'; wk = sys.argv[3] if len(sys.argv) > 3 else '4'
proj = os.path.dirname(rot); nome = os.path.basename(proj); b = os.path.join(proj, 'build'); os.makedirs(b, exist_ok=True)
mudo, mix, final = os.path.join(b, 'mudo.mp4'), os.path.join(b, 'mix.wav'), os.path.join(proj, nome + '.mp4')
subprocess.check_call(['python3', os.path.join(AQUI, 'clipe_quadros.py')])
subprocess.check_call(['node', os.path.join(AQUI, 'render.js'), rot, mudo, fps, '0', '', wk])
subprocess.check_call(['python3', os.path.join(AQUI, 'mixar.py'), rot, mix])
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-i', mix, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final])
print('vídeo pronto:', final)
