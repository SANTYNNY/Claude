"""Vozes estilo cartoon: tom e timbre exagerados por personagem.
Gera as falas da prévia com Piper e trata (tom, ritmo, volume). Saída: vozes/<id>.wav 48 kHz mono."""
import subprocess, os, sys
M = sys.argv[1]  # pasta dos modelos .onnx
PERFIL = {  # tom (desloca voz e timbre juntos = efeito desenho), filtro de timbre
 'ne': (1.30, "equalizer=f=2800:t=q:w=1.2:g=5"),
 'lu': (0.80, "asoftclip=type=tanh,equalizer=f=180:t=q:w=1:g=4,equalizer=f=1500:t=q:w=1:g=3"),
 'pr': (1.20, "equalizer=f=1100:t=q:w=0.8:g=8,highpass=f=300"),
 'jo': (1.34, "equalizer=f=3000:t=q:w=1:g=4"),
 'co': (1.0, "highpass=f=150"),
 'na': (0.86, "equalizer=f=120:t=q:w=1:g=5,aecho=0.8:0.5:60:0.18"),
}
FALAS = [  # id, voz, tom, ritmo, texto
 ("lu1","es_ES-davefx-medium",0.92,1.0,"Neymar. Ven acá."),
 ("lu2","es_ES-davefx-medium",0.92,0.92,"Sábado... banco."),
 ("ne1","pt_BR-faber-medium",1.10,1.08,"Banco?! Mister, eu sou o Neymar!"),
 ("lu3","es_ES-davefx-medium",0.92,0.97,"Por eso. Banco con almohada. Para que estés cómodo... hasta que te vayas."),
 ("ne2","pt_BR-faber-medium",1.12,1.1,"Quem te mandou isso?!"),
 ("lu4","es_ES-davefx-medium",0.92,0.9,"Tu mamá."),
 ("ne3","pt_BR-faber-medium",1.08,0.95,"Aqui... o sol é meu."),
 ("na1","pt_BR-cadu-medium",0.90,0.98,"Duzentos e vinte e dois milhões de euros. A maior transferência da história."),
 ("pr1","fr_FR-tom-medium",0.96,0.95,"Bienvenue, Neymar. Paris est à vous."),
 ("jo1","pt_BR-cadu-medium",1.06,1.05,"Neymar, você veio pelo dinheiro?"),
 ("ne4","pt_BR-faber-medium",1.08,1.0,"Não, não. Nunca foi pelo dinheiro. Eu vim por um desafio maior."),
 ("na2","pt_BR-cadu-medium",0.88,0.9,"Seis anos depois."),
 ("lu5","es_ES-davefx-medium",0.92,0.9,"Hola, Ney."),
 ("ne0","pt_BR-faber-medium",1.0,1.0,"Lá lá lá... larará... lá lá."),
 ("co1","pt_BR-cadu-medium",1.0,0.8,"Néi... már!"),
 ("co2","pt_BR-faber-medium",1.0,0.8,"Néi... már!"),
 ("lu6","es_ES-davefx-medium",0.90,0.85,"Banco."),
 ("ne5","pt_BR-faber-medium",1.18,1.15,"De novo?!"),
]
for i,v,tom,rit,txt in FALAS:
    raw=f"vozes/{i}_raw.wav"; out=f"vozes/{i}.wav"
    subprocess.run(["piper","-m",f"{M}/{v}.onnx","-f",raw],input=txt.encode(),check=True,capture_output=True)
    sr=int(subprocess.check_output(["ffprobe","-v","0","-show_entries","stream=sample_rate","-of","csv=p=0",raw]).strip())
    tom,extra=PERFIL[i[:2]]
    rit=rit*1.12  # cartoon fala mais rápido
    at=rit/tom
    f=f"asetrate={int(sr*tom)},aresample=48000,atempo={at:.3f},highpass=f=70,{extra},acompressor=threshold=-18dB:ratio=4,loudnorm=I=-15:TP=-1.5"
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-i",raw,"-af",f,"-ar","48000","-ac","1",out],check=True)
    os.remove(raw)
    d=subprocess.check_output(["ffprobe","-v","0","-show_entries","format=duration","-of","csv=p=0",out]).strip().decode()
    print(i,d)
