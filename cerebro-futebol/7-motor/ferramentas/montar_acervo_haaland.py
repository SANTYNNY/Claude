# Organiza no acervo tudo o que foi usado no vídeo "Haaland: a gaiola de ouro" (rodado uma vez; serve de exemplo para os próximos)
import os, re, shutil, subprocess, sys
RAIZ = '/home/user/Claude'
P = RAIZ + '/videos-futebol/haaland-gaiola'
A = RAIZ + '/cerebro-futebol/6-acervo'
CUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/807960410864/scratchpad/prev'
def cp(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(src): shutil.copy2(src, dst)
    else: print('FALTA', src)

# fotos normais: pasta da pessoa / codigo_descricao
fotos = {
 'F01_city_serio.jpg': 'haaland', 'F02_2034.webp': 'haaland', 'F03_molde.jpg': 'haaland', 'F04_salzburg.jpg': 'haaland',
 'F05_meditacao.jpg': 'haaland', 'F06_raiola.jpg': 'mino-raiola', 'F07_rafaela.webp': 'rafaela-pimenta', 'F08_apontando.jpg': 'haaland',
 'F09_taca_champions.jpg': 'haaland', 'F10_messi_haaland.webp': 'haaland', 'F11_abraco_guardiola.jpg': 'guardiola',
 'F12_guardiola_tchau.jpg': 'guardiola', 'F13_maresca.jpg': 'maresca', 'F14_rodri.jpg': 'rodri', 'F15_noruega_brasil.jpg': 'haaland',
 'F16_juiz.jpg': 'haaland', 'F17_bryne.jpg': 'haaland', 'F18_riquelme.jpg': 'enrique-riquelme', 'F19_pai.webp': 'alf-inge-haaland',
 'F20_leeds.webp': 'haaland', 'F21_guardiola_serio.webp': 'guardiola', 'F22_assinando.webp': 'haaland', 'F23_messi_bola_ouro.jpg': 'messi',
 'F24_real_x_city_2025.jpg': 'jogos', 'F25_city_camisa.webp': 'haaland', 'F26_city_agasalho.webp': 'haaland',
}
for f, quem in fotos.items():
    cp(f'{P}/imagens/{f}', f'{A}/pessoas/{quem}/fotos/{f}')
# recortes PNG (fundo transparente) -> mesma pessoa
pngs = {'F01': 'haaland/F01_city_serio', 'F02': 'haaland/F02_2034', 'F02b': 'haaland/F02b_2034_recorte_limpo', 'F03': 'haaland/F03_molde',
 'F04': 'haaland/F04_salzburg', 'F04b': 'haaland/F04b_salzburg_recorte_limpo', 'F05': 'haaland/F05_meditacao', 'F06': 'mino-raiola/F06_raiola',
 'F07': 'rafaela-pimenta/F07_rafaela', 'F08': 'haaland/F08_apontando', 'F09': 'haaland/F09_taca_champions', 'F12': 'guardiola/F12_guardiola_tchau',
 'F13': 'maresca/F13_maresca', 'F15': 'haaland/F15_noruega_brasil', 'F17': 'haaland/F17_bryne', 'F18': 'enrique-riquelme/F18_riquelme',
 'F19': 'alf-inge-haaland/F19_pai_com_haaland', 'F21': 'guardiola/F21_guardiola_serio', 'H1': 'haaland/F25_city_camisa', 'H2': 'haaland/F26_city_agasalho',
 'MU1': 'musiala/musiala_jogo'}
for k, dst in pngs.items():
    quem, nome = dst.split('/')
    cp(f'{CUT}/{k}.png', f'{A}/pessoas/{quem}/png/{nome}.png')
# escudos
esc = {'E01_city.png': 'manchester-city.png', 'E02_dortmund.webp': 'borussia-dortmund.webp', 'E03_salzburg.png': 'rb-salzburg.png',
 'E04_molde.png': 'molde.png', 'E05_real.png': 'real-madrid.png', 'E06_barcelona.webp': 'barcelona.webp', 'E07_premier.webp': 'liga-premier-league.webp',
 'E08_noruega.png': 'selecao-noruega.png', 'E09_cbf.webp': 'selecao-brasil-cbf.webp', 'E10_palace.png': 'crystal-palace.png', 'E11_arsenal.webp': 'arsenal.webp'}
for f, n in esc.items(): cp(f'{P}/imagens/{f}', f'{A}/escudos/{n}')
cp(RAIZ + '/videos-futebol/musiala-capa/imagens/escudo_bayern.webp', f'{A}/escudos/bayern-de-munique.webp')
# Musiala
for f in ['musiala_jogo.webp', 'musiala_retrato.png', 'musiala_chao.jpg']:
    cp(f'{RAIZ}/videos-futebol/musiala-capa/imagens/{f}', f'{A}/pessoas/musiala/fotos/{f}')
# objetos / ilustrações
for f, n in {'G01_gaiola.jpg': 'gaiola-dourada.jpg', 'G02_porta.jpg': 'porta-aberta.jpg', 'G03_chave.jpg': 'chave.jpg', 'G04_contrato.jpg': 'contrato-assinado-2034.jpg'}.items():
    cp(f'{P}/imagens/{f}', f'{A}/objetos/{n}')
# logo do canal
cp(f'{P}/imagens/LOGO_canetando_extraida.png', f'{A}/logos/canetando/logo_canetando.png')
# animação de inscreva-se do usuário (fundo verde)
cp(f'{P}/fontes/inscreva.mp4', f'{A}/animacoes/inscreva-se_fundo_verde.mp4')

# trechos de vídeo usados (6 s a partir de cada início usado), 1080p, sem cortar a marca d'água de terceiros
descr = {'V01': 'haaland_salzburg_gols', 'V02': 'haaland_dortmund_gols', 'V03': 'haaland_city_premier_22-23_gols', 'V04': 'final_champions_2023_city',
 'V09': 'final_copa_inglaterra_2025_palace_x_city', 'V10': 'guardiola_despedida_2026', 'V11': 'noruega_x_brasil_copa_2026_vertical',
 'V12': 'city_x_arsenal_var_vertical', 'V13': 'haaland_entrevista_napoli', 'V14': 'haaland_gol_leeds', 'V16': 'rafaela_pimenta_entrevista'}
src = open(f'{P}/previa_v3.py').read() + open(f'{P}/video_completo.py').read()
usos = sorted(set((m.group(1), float(m.group(2))) for m in re.finditer(r"'(V\d\d)',\s*([0-9.]+)", src)))
for v, ini in usos:
    entrada = f'{P}/fontes/{v}.mp4'
    saida = f'{A}/videos/trechos/{v}_{descr[v]}_{int(ini):04d}s.mp4'
    if os.path.exists(saida): continue
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(max(0, ini - 0.5)), '-i', entrada, '-t', '6.5', '-vf', "scale='min(1920,iw)':-2",
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-c:a', 'aac', '-b:a', '128k', saida])
print(len(usos), 'trechos')
