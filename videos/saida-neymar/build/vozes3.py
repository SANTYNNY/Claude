"""Vozes da v3 do episódio "O Adeus do Camisa 11" (edge-tts, com tempo de cada palavra). Saída: ../audio3/<cod>.mp3 + falas.json"""
import ssl, json, asyncio, edge_tts, edge_tts.network as n, edge_tts.communicate as c
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt'); n.SSL_CTX = ctx; c.SSL_CTX = ctx
VOZ = {
 'narrador': ('en-US-BrianMultilingualNeural', '-4%', '-6Hz'),
 'neymar':   ('pt-BR-AntonioNeural', '+10%', '+14Hz'),
 'messi':    ('es-AR-TomasNeural', '-6%', '-2Hz'),
 'tonho':    ('en-US-AndrewMultilingualNeural', '+20%', '+14Hz'),
 'tecnico':  ('es-ES-AlvaroNeural', '-4%', '-8Hz'),
 'jogador2': ('pt-PT-DuarteNeural', '+12%', '+6Hz'),
 'motorista': ('fr-FR-HenriNeural', '-2%', '-6Hz'),
 'cartola':  ('fr-FR-YvesNeural', '+0%', '-2Hz'),
 'reporter': ('pt-BR-FranciscaNeural', '+8%', '+0Hz'),
}
FALAS = [
 ('nar1', 'narrador', 'Barcelona, agosto de dois mil e dezessete.'),
 ('nar2', 'narrador', 'O Barça acabou de perder pro Real Madrid... e alguém está pensando em ir embora.'),
 ('m1', 'messi', '¿Qué te pasa, Ney? Parece que perdiste vos solo.'),
 ('n1', 'neymar', 'Leo... eu tô pensando em sair.'),
 ('m2', 'messi', '¿Salir de la ducha? Si ni entraste.'),
 ('n2', 'neymar', 'Do Barça, Leo!'),
 ('t1', 'tonho', 'Eu não ouvi nada. Tô aqui passando creme.'),
 ('m3', 'messi', '¿Y adónde vas a ir? ¿A ganar menos que acá?'),
 ('n3', 'neymar', 'Tem um clube de Paris que paga a multa inteira. Duzentos e vinte e dois milhões.'),
 ('m4', 'messi', '¿Doscientos veinti... qué?'),
 ('n4', 'neymar', 'Aqui não dá pra conversar. Tem ouvido em todo armário.'),
 ('m5', 'messi', 'Esta noche paso por tu casa. Y preparás el videojuego, que hoy te gano.'),
 ('m6', 'messi', 'Con esta casa, yo también pediría aumento.'),
 ('n5', 'neymar', 'Chegou na hora, Leo. O jogo tá pausado faz duas horas.'),
 ('m7', 'messi', 'Pausaste porque ibas perdiendo.'),
 ('m8', 'messi', 'Bueno. Contame en serio. ¿Por qué te querés ir?'),
 ('n6', 'neymar', 'Leo, eu amo o Barça. Mas a renovação travou. O clube tá com problema financeiro e não chega num acordo comigo.'),
 ('m9', 'messi', 'Acá todos tenemos problemas. Yo hace diez años que pido un lateral.'),
 ('n7', 'neymar', 'E tem outra: do seu lado eu sou sempre o segundo. No PSG eu vou ser o protagonista.'),
 ('m10', 'messi', '¿Y ya decidiste?'),
 ('n8', 'neymar', 'Acho que vou pro PSG mesmo, Leo.'),
 ('m11', 'messi', 'Andá. Si es lo que querés, estoy con vos.'),
 ('m12', 'messi', 'Y gol. Ya estás jugando como uno del PSG.'),
 ('t2', 'tonho', 'Ó... o traidor chegou.'),
 ('j1', 'jogador2', 'Fala baixo, ele ainda tá no grupo do zap.'),
 ('t3', 'tonho', 'Até pra ir embora ele dá caneta.'),
 ('l1', 'tecnico', '¡Neymar! ¡Hoy entrenás... con el colete de suplente!'),
 ('n9', 'neymar', 'Reserva?! Eu?!'),
 ('l2', 'tecnico', 'Tranquilo. En París vas a ser titular... de la conferencia de prensa.'),
 ('m13', 'messi', 'Andá a buscar tu propio sol, Ney.'),
 ('m14', 'messi', 'Y devolveme el control del Play.'),
 ('nar3', 'narrador', 'E o camisa onze foi procurar o próprio sol.'),
 ('mo1', 'motorista', 'Monsieur, ici à Paris, le soleil se montre deux fois par an.'),
 ('c1', 'cartola', 'Bienvenue, mon investissement le plus cher... euh... ma star!'),
 ('re1', 'reporter', 'Neymar, por que o PSG?'),
 ('n10', 'neymar', 'Eu queria um desafio maior. E aqui eu sou o cara da capa.'),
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
    open(f'../audio3/{cod}.mp3', 'wb').write(audio)
    return {'cod': cod, 'quem': quem, 'texto': txt, 'palavras': pal}
async def main():
    import sys, os
    so = sys.argv[1:]                                     # python3 vozes.py mo1 c1 → refaz só essas e mantém o resto
    velho = {f['cod']: f for f in json.load(open('../audio3/falas.json'))} if so and os.path.exists('../audio3/falas.json') else {}
    out = [await gera(*f) if (not so or f[0] in so) else velho[f[0]] for f in FALAS]
    json.dump(out, open('../audio3/falas.json', 'w'), ensure_ascii=False, indent=1)
    tot = 0
    for f in out:
        d = f['palavras'][-1]['e']; tot += d; print(f['cod'], f['quem'], len(f['palavras']), round(d, 2))
    print('total fala', round(tot, 1))
asyncio.run(main())
