"""Gera o bruto cortado (sem respiros): build/out/cortado.mp4 (vídeo) e build/out/voz.wav (áudio)."""
import json, os, subprocess, sys, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=sys.argv[1]; OUT=f"{HERE}/out"; os.makedirs(OUT,exist_ok=True)
keep=json.load(open(f"{HERE}/cortes.json")); FPS=30
expr="+".join(f"between(n\\,{a}\\,{b-1})" for a,b in keep)
subprocess.run(["ffmpeg","-v","error","-y","-i",SRC,"-vf",f"select='{expr}',setpts=N/{FPS}/TB","-an","-r",str(FPS),"-c:v","libx264","-crf","14","-preset","fast","-g","15",f"{OUT}/cortado.mp4"],check=True)
SR=48000
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",SRC,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,dtype=np.float32)
F=int(SR*0.006); parts=[]
for x,y in keep:
    s=a[int(x*SR/FPS):int(y*SR/FPS)].copy()
    if len(s)>2*F: s[:F]*=np.linspace(0,1,F); s[-F:]*=np.linspace(1,0,F)
    parts.append(s)
v=np.concatenate(parts)
# leve compressão/normalização: pico em -1 dBFS
v=v/np.abs(v).max()*0.89
(v*32767).astype("<i2").tofile(f"{OUT}/voz.pcm")
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","1","-i",f"{OUT}/voz.pcm","-af","highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5:LRA=7",f"{OUT}/voz.wav"],check=True)
os.remove(f"{OUT}/voz.pcm")
print("ok", sum(b-a for a,b in keep), "quadros")
