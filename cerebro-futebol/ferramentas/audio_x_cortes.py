# Cruza eventos de áudio com cortes e mede a "cama" de música nas pausas da fala
import json, numpy as np, sys
for n in sys.argv[1:]:
    a=json.load(open(f'out/dados/{n}_audio.json')); c=np.load(f'out/dados/{n}_audio_curvas.npz')
    db=c['rms_db']; t=np.arange(len(db))*0.1
    try: tr=json.load(open(f'out/dados/{n}_trechos.json')); cuts=[x['t_ini'] for x in tr['trechos'][1:]]
    except: cuts=[]
    ev=a['eventos']; et=np.array([e[0] for e in ev]) if ev else np.array([])
    near=lambda x,ty: any(abs(e[0]-x)<=0.2 and e[1]==ty for e in ev)
    imp=sum(near(x,'impacto_grave') for x in cuts); wh=sum(near(x,'whoosh_ruido_agudo') for x in cuts)
    try:
        T=json.load(open(f'out/dados/{n}_transcricao.json')); words=[w for s in T for w in s['palavras']]
        speech=np.zeros(len(db),bool)
        for w in words: speech[int(w[0]*10):int(w[1]*10)+1]=True
        gaps=~speech
        wpm=len(words)/(a['duracao_s']/60)
        res=f"fala {db[speech].mean():.1f} dB | pausas {db[gaps].mean():.1f} dB (p10 {np.percentile(db[gaps],10):.1f}) | palavras/min {wpm:.0f} | fala ocupa {speech.mean()*100:.0f}%"
    except Exception as e: res='sem transcrição '+str(e)
    print(n,'| cortes',len(cuts),'| corte c/ impacto grave',imp,'| c/ whoosh',wh,'| eventos/min',round(len(ev)/(a['duracao_s']/60),1),'|',res)
