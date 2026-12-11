"""Cria um projeto novo de vídeo do Canetando já com o motor validado.
Uso: python3 cerebro-futebol/7-motor/novo_projeto.py <nome-do-projeto>
Cria videos-futebol/<nome>/ com: imagens/ fontes/ narracao/ recortes/ capa/ saida/, o motor (colagem + híbrido + áudio),
o exemplo completo do Haaland para copiar planos, a logo do canal e um MATERIAIS.md para preencher."""
import os, sys, shutil, re
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
nome = re.sub(r'[^a-z0-9-]+', '-', sys.argv[1].lower()).strip('-')
P = os.path.join(RAIZ, 'videos-futebol', nome)
if os.path.exists(P): sys.exit(f'já existe: {P}')
for d in ['imagens', 'fontes', 'narracao', 'recortes', 'capa', 'saida']: os.makedirs(os.path.join(P, d))
M = os.path.join(AQUI, 'modelo')
shutil.copy(os.path.join(M, 'motor_colagem.py'), P)
for f in ['motor_hibrido.py', 'exemplo_video_completo_haaland.py']:
    s = open(os.path.join(M, f)).read().replace('previa_v2', 'motor_colagem').replace('previa_v3', 'motor_hibrido')
    open(os.path.join(P, f), 'w').write(s)
for f in ['audio_previa.py', 'audio_previa_v2.py', 'audio_completo.py']: shutil.copy(os.path.join(M, f), P)
shutil.copy(os.path.join(RAIZ, 'cerebro-futebol', '6-acervo', 'logos', 'canetando', 'logo_canetando.png'), os.path.join(P, 'imagens', 'LOGO_canetando_extraida.png'))
open(os.path.join(P, '.gitignore'), 'w').write('fontes/\nsaida/\n__pycache__/\n')
open(os.path.join(P, 'MATERIAIS.md'), 'w').write(f"""# {nome}: lista de materiais

Antes de pedir material ao usuário, procure no acervo: `cerebro-futebol/6-acervo/acervo.json` e as folhas em `6-acervo/folhas/`.
Peça só o que faltar. Códigos: V01.. vídeos, F01.. fotos, E01.. escudos, G01.. objetos/ilustrações.

## Blocos da narração
| Bloco | Tempo | Assunto | Estilo (colagem / imagem real / gols) |
|---|---|---|---|

## Vídeos (canais de fã ou compilação; nunca FIFA, Globo, CazéTV, TNT, ESPN, Sky, canal oficial de liga)
| Código | Bloco | O que é | Já no acervo? |
|---|---|---|---|

## Fotos (alta resolução)
| Código | Foto | Já no acervo? |
|---|---|---|

## Escudos
| Código | Clube | Já no acervo? |
|---|---|---|
""")
print('criado', P)
print('próximo: narração em narracao/narracao.mp3, materiais em fontes/ e imagens/, recortes PNG em recortes/;')
print('copie exemplo_video_completo_haaland.py para video.py e troque os PLANOS.')
