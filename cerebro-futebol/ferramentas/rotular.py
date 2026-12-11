# Re-rotula o movimento de câmera de cada trecho com limiares calibrados pela inspeção visual
import json, sys
def rot(t):
    if 'zoom_total_%' not in t: return 'curto (<3 quadros)'
    z=t['zoom_total_%']; px=t['pan_x_px']; ty=t['tilt_y_px']; tr=t['tremor']; d=t['dur_s']; lab=[]
    if abs(z)>=3: lab.append(('zoom-in' if z>0 else 'zoom-out')+(' rápido' if abs(z)/max(d,0.1)>8 else ' lento'))
    if abs(px)>60: lab.append('pan-esq' if px>0 else 'pan-dir')
    if abs(ty)>60: lab.append('tilt-cima' if ty>0 else 'tilt-baixo')
    if tr>8: lab.append('agitação alta (shake ou muito movimento na imagem)')
    elif tr>3.5: lab.append('tremor leve (câmera na mão/transmissão)')
    if not lab: lab.append('parado')
    return ' + '.join(lab)
for n in sys.argv[1:]:
    p=f'out/dados/{n}_trechos.json'; d=json.load(open(p))
    for t in d['trechos']: t['camera']=rot(t)
    json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
    if '--ver' in sys.argv[-1:] : pass
print('ok')
