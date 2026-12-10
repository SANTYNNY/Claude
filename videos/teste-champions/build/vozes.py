"""Gera uma fala por arquivo (mp3) e o tempo de cada palavra (json), com edge-tts."""
import ssl, json, asyncio, sys, edge_tts, edge_tts.network as n, edge_tts.communicate as c
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt'); n.SSL_CTX = ctx; c.SSL_CTX = ctx
VOZ = {
 'clovis':  ('pt-BR-AntonioNeural', '+0%', '-7Hz'),            # técnico vaidoso (CH-ARQ-01): grave e lento
 'juninho': ('en-US-AndrewMultilingualNeural', '+22%', '+14Hz'), # puxa-saco (CH-ARQ-07): agudo e nervoso
}
FALAS = [
 ('f1', 'juninho', 'Ele tá chegando! Ele tá chegando! Gente, todo mundo em posição!'),
 ('f2', 'clovis',  'Respeito. Eu sou o técnico mais premiado desta sala.'),
 ('f3', 'juninho', 'Meu grande mestre! Como foi o dia?'),
 ('f4', 'clovis',  'Péssimo. A minha zaga está acabando com as minhas costas.'),
 ('f5', 'clovis',  'Desculpem o atraso. Eu estava na reunião da minha demissão.'),
 ('f6', 'clovis',  'Quer dizer... da minha renovação.'),
 ('f7', 'clovis',  'É a imprensa. Eles dizem que o meu time não se diverte. Mentira.'),
 ('f8', 'clovis',  'Por isso, hoje à noite tem festa. E a presença é obrigatória.'),
]
async def gera(cod, quem, txt):
    v, r, p = VOZ[quem]
    com = edge_tts.Communicate(txt, v, rate=r, pitch=p, boundary='WordBoundary')
    audio, pal = b'', []
    async for ch in com.stream():
        if ch['type'] == 'audio': audio += ch['data']
        elif ch['type'] == 'WordBoundary':
            pal.append({'w': ch['text'], 's': ch['offset']/1e7, 'e': (ch['offset']+ch['duration'])/1e7})
    open(f'../audio/{cod}.mp3', 'wb').write(audio)
    return {'cod': cod, 'quem': quem, 'texto': txt, 'palavras': pal}
async def main():
    out = [await gera(*f) for f in FALAS]
    json.dump(out, open('../audio/falas.json', 'w'), ensure_ascii=False, indent=1)
    for f in out: print(f['cod'], len(f['palavras']), f['palavras'][-1]['e'] if f['palavras'] else None)
asyncio.run(main())
