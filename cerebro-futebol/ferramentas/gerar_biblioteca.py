# Gera biblioteca.json: números medidos (ritmo, cor, áudio, apresentador) + tokens de cor e fontes, para uso direto no código de edição.
# Uso: python3 ferramentas/gerar_biblioteca.py   (rodar depois de gerar_indice.py)
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f'{R}/5-referencias/dados'
idx = json.load(open(f'{R}/indice.json'))['codigos']
V = {'E1': 'E1_estilo', 'E2': 'E2_formacao', 'E3': 'E3_lances', 'L2': 'L2_igor', 'L1': 'L1_champions'}
PALAVRAS_MIN = {'E1': 155, 'E2': 141, 'E3': 167, 'L2': 207, 'L1': 212}
ACAB = {'E1': {'brilho': 75, 'saturacao': 101, 'vinheta_borda_centro': 0.39, 'grao': 0.4, 'quase_pb_%': 16},
        'E2': {'brilho': 54, 'saturacao': 160, 'vinheta_borda_centro': 0.67, 'grao': 0.4, 'quase_pb_%': 0},
        'E3': {'brilho': 114, 'saturacao': 99, 'vinheta_borda_centro': 1.0, 'grao': 1.2, 'quase_pb_%': 1},
        'L2': {'brilho': 127, 'saturacao': 94, 'grao': 1.0, 'quase_pb_%': 5},
        'L1': {'brilho': 86, 'saturacao': 119, 'vinheta_borda_centro': 1.05, 'grao': 2.1, 'quase_pb_%': 6}}
CORTES_WHOOSH = {'E1': [21, 67], 'E2': [15, 27], 'E3': [14, 40], 'L2': [153, 422], 'L1': [175, 1124]}
videos = {}
for k, n in V.items():
    T = json.load(open(f'{D}/{n}_trechos.json')); A = json.load(open(f'{D}/{n}_audio.json'))
    tr = json.load(open(f'{D}/{n}_trilha_trechos.json'))
    v = {'arquivo_dados': n, 'fps': T['fps'], 'quadros': T['quadros'], 'duracao_s': T['duracao_s'],
         'ritmo': {k2: T[k2] for k2 in ['cortes', 'cortes_por_min', 'plano_medio_s', 'plano_mediano_s', 'p10_s', 'p90_s']},
         'flashes_brancos': len(T.get('flashes_brancos_t', [])),
         'audio': {'lufs': A['loudness_integrada_LUFS'], 'lra': A['LRA_LU'], 'bpm_estimado': round(A['bpm_estimado']),
                   'palavras_por_min': PALAVRAS_MIN[k], 'cortes_com_whoosh': CORTES_WHOOSH[k],
                   'trilha_trechos': len(tr), 'trilha': [{'ini_s': round(float(t['ini_s']), 1), 'fim_s': round(float(t['fim_s']), 1), 'tom': t['tom'], 'bpm': t['bpm']} for t in tr]},
         'acabamento': ACAB[k]}
    p = f'{D}/{n}_apresentador_x_insercoes.json'
    if os.path.exists(p):
        P = json.load(open(p)); v['apresentador'] = {x: P[x] for x in P if x not in ('video', 'blocos')}
    videos[k] = v
cores = {c[4:]: {'hex': e.get('hex'), 'uso': e.get('uso')} for c, e in idx.items() if c.startswith('COR-')}
bib = {
 'sobre': 'Números medidos nos 5 vídeos de referência + tokens para a edição. Documentos em cerebro-futebol/*.md; códigos em indice.json.',
 'videos': videos,
 'cores': cores,
 'significado_das_cores': {'verde': 'certo, chave, espaço, dinheiro', 'vermelho': 'erro, perigo, drama, rival', 'amarelo': 'informação, fato, número, atenção', 'azul': 'dúvida, pergunta', 'dourado': 'protagonista'},
 'fontes_sugeridas': {'TXT-01 legenda do gancho': 'Bangers / Komika Axis', 'TXT-02 frase com palavra vermelha': 'Poppins ExtraBold',
                      'TXT-03 palavra gigante': 'Archivo Black / Montserrat Black', 'TXT-06 citação em papel': 'Oswald SemiBold',
                      'TXT-07 a TXT-11 caixas, nomes e capítulos': 'Inter Tight Black + Inter', 'TXT-13 nome serifado': 'Playfair Display',
                      'números e placares': 'Bebas Neue'},
 'tamanhos_em_1080p_px': {'TXT-03': [120, 200], 'TXT-11 titulo': 95, 'TXT-11 subtitulo': 45, 'TXT-01': 85, 'TXT-07': 55},
 'animacao_quadros_24fps': {'MOV-12 pop': [4, 6], 'MOV-14 barra': [6, 10], 'MOV-15 deslizar': [6, 10], 'MOV-16 seta': [10, 20], 'TR-02 flash': [2, 4], 'TR-04 glitch': [3, 8]},
 'regras_de_ritmo': {'gancho_longo_s': [45, 60], 'plano_gancho_s': [0.7, 1.05], 'bloco_apresentador_mediano_s': [5.25, 5.75],
                     'insercao_mediana_s': [7.4, 8.25], 'capitulo_a_cada_min': [1.5, 3], 'troca_de_trilha_s': [16, 37], 'virada_mas_a_cada_s': [30, 60]},
 'mixagem': {'lufs_alvo': -14, 'trilha_abaixo_da_voz_db': [6, 7], 'whoosh_abaixo_da_voz_db': [10, 15], 'silencio_total': 'nunca'}}
json.dump(bib, open(f'{R}/biblioteca.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(cores), 'cores')
