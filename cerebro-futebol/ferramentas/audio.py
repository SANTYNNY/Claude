# Análise de áudio: volume (RMS), loudness, centróide, onsets, BPM, separação harmônico/percussivo, eventos (whoosh/impacto/riser)
import sys, json, numpy as np, librosa, subprocess, re
name=sys.argv[1]; y,sr=librosa.load(f'audio/{name}.wav',sr=16000,mono=True)
hop=1600  # 0,1 s
rms=librosa.feature.rms(y=y,frame_length=3200,hop_length=hop)[0]
cent=librosa.feature.spectral_centroid(y=y,sr=sr,n_fft=2048,hop_length=hop)[0]
flat=librosa.feature.spectral_flatness(y=y,n_fft=2048,hop_length=hop)[0]
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop))
freqs=librosa.fft_frequencies(sr=sr,n_fft=2048)
low=S[freqs<150].sum(0); mid=S[(freqs>=300)&(freqs<3400)].sum(0); high=S[freqs>=4000].sum(0); tot=S.sum(0)+1e-9
H,P=librosa.decompose.hpss(S)
harm=H.sum(0)/(tot); perc=P.sum(0)/(tot)
on=librosa.onset.onset_strength(y=y,sr=sr,hop_length=512)
tempo,beats=librosa.beat.beat_track(onset_envelope=on,sr=sr,hop_length=512)
onsets=librosa.onset.onset_detect(onset_envelope=on,sr=sr,hop_length=512,units='time',backtrack=False)
# eventos: impacto = salto forte de energia grave; whoosh = ruído largo (flatness alta) com subida+queda de agudos curta
db=librosa.amplitude_to_db(rms+1e-9,ref=np.max)
lowdb=librosa.amplitude_to_db(low+1e-9,ref=np.max); highdb=librosa.amplitude_to_db(high+1e-9,ref=np.max)
ev=[]
for i in range(2,len(db)-3):
    if lowdb[i]-np.median(lowdb[max(0,i-20):i])>12 and lowdb[i]>=lowdb[i-1] and lowdb[i]>=lowdb[i+1]: ev.append([round(i*0.1,1),'impacto_grave'])
    if highdb[i]-np.median(highdb[max(0,i-20):i])>10 and flat[i]>np.percentile(flat,85) and highdb[i]>=highdb[i-1] and highdb[i]>=highdb[i+1]: ev.append([round(i*0.1,1),'whoosh_ruido_agudo'])
# silêncios (buracos de música/fala)
sil=[]; st=None
for i,v in enumerate(db):
    if v<-45 and st is None: st=i
    if v>=-45 and st is not None:
        if i-st>=3: sil.append([round(st*0.1,1),round(i*0.1,1)])
        st=None
lufs=subprocess.run(['ffmpeg','-hide_banner','-i',f'audio/{name}_44k.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=re.findall(r'I:\s+(-?[\d.]+) LUFS',lufs); LRA=re.findall(r'LRA:\s+([\d.]+) LU',lufs); TP=None
res={'video':name,'duracao_s':round(len(y)/sr,2),'loudness_integrada_LUFS':float(I[-1]) if I else None,'LRA_LU':float(LRA[-1]) if LRA else None,
 'bpm_estimado':float(np.atleast_1d(tempo)[0]),'onsets_por_s':round(len(onsets)/(len(y)/sr),2),
 'razao_harmonica_media':round(float(harm.mean()),3),'razao_percussiva_media':round(float(perc.mean()),3),
 'centroide_medio_hz':round(float(cent.mean()),1),'silencios_>0.3s':sil,'eventos':ev}
json.dump(res,open(f'out/dados/{name}_audio.json','w'),ensure_ascii=False)
np.savez_compressed(f'out/dados/{name}_audio_curvas.npz',rms_db=db,cent=cent,flat=flat,low=lowdb,high=highdb,harm=harm,perc=perc)
print(name,{k:v for k,v in res.items() if k not in('eventos','silencios_>0.3s')},'eventos',len(ev),'silencios',len(sil))
