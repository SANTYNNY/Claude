"""Vozes do teste Messi x Neymar (caricatura/paródia). Saída: ../audio/craques/*.mp3 + falas.json"""
import ssl, json, asyncio, edge_tts, edge_tts.network as n, edge_tts.communicate as c
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt'); n.SSL_CTX = ctx; c.SSL_CTX = ctx
VOZ = {'neymar': ('pt-BR-AntonioNeural', '+12%', '+14Hz'),   # debochado, rápido
       'messi':  ('es-AR-TomasNeural', '-8%', '-2Hz')}       # seco, calmo
FALAS = [
 ('n1', 'neymar', 'Messi, voltei pro Santos! Agora o camisa dez da Vila sou eu!'),
 ('m1', 'messi',  'Ney... yo gané el Mundial.'),
 ('n2', 'neymar', 'Precisava falar isso de novo?'),
 ('m2', 'messi',  'Sí.'),
]
async def gera(cod, quem, txt):
    v, r, p = VOZ[quem]
    com = edge_tts.Communicate(txt, v, rate=r, pitch=p, boundary='WordBoundary')
    audio, pal = b'', []
    async for ch in com.stream():
        if ch['type'] == 'audio': audio += ch['data']
        elif ch['type'] == 'WordBoundary':
            pal.append({'w': ch['text'], 's': ch['offset'] / 1e7, 'e': (ch['offset'] + ch['duration']) / 1e7})
    open(f'../audio/craques/{cod}.mp3', 'wb').write(audio)
    return {'cod': cod, 'quem': quem, 'texto': txt, 'palavras': pal}
async def main():
    out = [await gera(*f) for f in FALAS]
    json.dump(out, open('../audio/craques/falas.json', 'w'), ensure_ascii=False, indent=1)
    for f in out: print(f['cod'], len(f['palavras']), f['palavras'][-1]['e'])
asyncio.run(main())
