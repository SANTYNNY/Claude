"""Vozes do episódio "O Adeus do Camisa 11" (edge-tts, com tempo de cada palavra). Saída: ../audio/<cod>.mp3 + falas.json"""
import ssl, json, asyncio, edge_tts, edge_tts.network as n, edge_tts.communicate as c
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt'); n.SSL_CTX = ctx; c.SSL_CTX = ctx
VOZ = {
 'narrador': ('en-US-BrianMultilingualNeural', '-4%', '-6Hz'),
 'neymar':   ('pt-BR-AntonioNeural', '+10%', '+14Hz'),
 'messi':    ('es-AR-TomasNeural', '-6%', '-2Hz'),
 'tonho':    ('en-US-AndrewMultilingualNeural', '+20%', '+14Hz'),
 'ramirez':  ('en-AU-WilliamMultilingualNeural', '-6%', '-12Hz'),
 'motorista': ('fr-FR-HenriNeural', '-2%', '-6Hz'),
 'cartola':  ('fr-FR-YvesNeural', '+0%', '-2Hz'),
 'reporter': ('pt-BR-FranciscaNeural', '+8%', '+0Hz'),
}
FALAS = [
 ('nar1', 'narrador', 'Barcelona, dois mil e dezessete. O Barça acabou de perder para o Real Madrid. E alguém... está pensando em ir embora.'),
 ('m1', 'messi', 'Tranquilo, Ney. Fue solo un partido.'),
 ('n1', 'neymar', 'Pra você foi só um jogo. Pra mim, foi o décimo que eu passei na sua sombra.'),
 ('n2', 'neymar', 'Leo... eu quero sair do Barça.'),
 ('m2', 'messi', '¿Salir de la ducha? Andá, yo te espero.'),
 ('n3', 'neymar', 'Do clube, Leo!'),
 ('t1', 'tonho', 'Eu não ouvi nada. Nadinha.'),
 ('m3', 'messi', '¿Sabés cómo llegué acá? Tenía trece años, era bajito, y nadie quería pagar mi tratamiento. Entonces un director agarró una servilleta, y escribió el contrato ahí mismo.'),
 ('m4', 'messi', 'Cada uno escribe su propia historia, Ney. La mía fue en una servilleta.'),
 ('n4', 'neymar', 'E a minha?'),
 ('m5', 'messi', 'La tuya va a ser en un cheque de doscientos veintidós millones.'),
 ('n5', 'neymar', 'Eu amo o Barça. Mas eu quero ser o protagonista. O cara da capa. E o Paris prometeu que a capa vai ser só minha. Dourada. Com meu nome em neon.'),
 ('n6', 'neymar', 'Já decidi, Leo. Eu vou.'),
 ('m6', 'messi', '¿Estás seguro?'),
 ('n7', 'neymar', 'Absoluto.'),
 ('m7', 'messi', 'Entonces andá. Si es lo que querés, estoy con vos.'),
 ('m8', 'messi', '¿Viste? Ya estás entrenando para jugar contra mí.'),
 ('t2', 'tonho', 'Olha ele aí... o traidor.'),
 ('t3', 'tonho', 'Traidor e milionário. Que combinação horrível. Será que ele me leva junto?'),
 ('r1', 'ramirez', 'Neymar! Hoje você treina... de colete.'),
 ('n8', 'neymar', 'Tá maluco?!'),
 ('t4', 'tonho', 'Desculpa! Foi o calor! E também o seu salário!'),
 ('m9', 'messi', 'Basta. Todavía es nuestro. Por unas... cuarenta y ocho horas más.'),
 ('nar2', 'narrador', 'E assim, o camisa onze deixou a sombra... e foi procurar o próprio sol.'),
 ('mo1', 'motorista', 'Monsieur, ici à Paris, le soleil se montre deux fois par an.'),
 ('c1', 'cartola', 'Bienvenue, mon investissement le plus cher... euh, je veux dire, ma star!'),
 ('re1', 'reporter', 'Neymar, você veio pelo dinheiro?'),
 ('n9', 'neymar', 'Claro que não. Eu vim pelo... pelo projeto.'),
 ('m10', 'messi', 'Suerte, Ney. Ah... y la tapa sigue siendo mía.'),
]
async def gera(cod, quem, txt):
    v, r, p = VOZ[quem]
    for tent in range(4):
        try:
            com = edge_tts.Communicate(txt, v, rate=r, pitch=p, boundary='WordBoundary')
            audio, pal = b'', []
            async for ch in com.stream():
                if ch['type'] == 'audio': audio += ch['data']
                elif ch['type'] == 'WordBoundary':
                    pal.append({'w': ch['text'], 's': ch['offset'] / 1e7, 'e': (ch['offset'] + ch['duration']) / 1e7})
            break
        except Exception as e:
            print('tenta de novo', cod, e); await asyncio.sleep(2)
    open(f'../audio/{cod}.mp3', 'wb').write(audio)
    return {'cod': cod, 'quem': quem, 'texto': txt, 'palavras': pal}
async def main():
    import sys, os
    so = sys.argv[1:]                                     # python3 vozes.py mo1 c1 → refaz só essas e mantém o resto
    velho = {f['cod']: f for f in json.load(open('../audio/falas.json'))} if so and os.path.exists('../audio/falas.json') else {}
    out = [await gera(*f) if (not so or f[0] in so) else velho[f[0]] for f in FALAS]
    json.dump(out, open('../audio/falas.json', 'w'), ensure_ascii=False, indent=1)
    tot = 0
    for f in out:
        d = f['palavras'][-1]['e']; tot += d; print(f['cod'], f['quem'], len(f['palavras']), round(d, 2))
    print('total fala', round(tot, 1))
asyncio.run(main())
