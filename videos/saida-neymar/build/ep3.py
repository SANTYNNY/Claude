"""O Adeus do Camisa 11 · v3 (roteiro-v3.md). Fundos 100% 3D (cenas3d/ e sala3d/), personagens 2D no mundo 3D.
Uso:  python3 ep3.py jobs          → escreve placas3/<cena>/jobs.json (depois: render3.sh)
      python3 ep3.py planos        → um quadro de cada plano em quadros3/ (conferência)
      python3 ep3.py               → áudio + todos os quadros
Curvas: deslocamento V05, push-in V02, travelling V17, chegada/reação V04, impacto V08, rebote V09, pose V10, aparece V11.
"""
from ep3_base import *
import cenarios as C

B.POSES['abraco'] = B.pose(tronco=(8, 0), cabeca=(6, 0), braco_e=(12, 75), antebraco_e=(-65, 70), braco_d=(12, 75), antebraco_d=(-65, 70))
SENT = 'sentado'

def mesa_estado(quem, T, depois=None, antes=None):
    """fala → None (boca automática); fora da fala → expressão pedida."""
    return None if E.falando(E.VOZ_DE[quem], T) else depois
def montar():
    # ============================================================ 1 · CAMP NOU (noite)
    diz('nar1', 0.6); som('torcida', 0.0)
    def j_aereo(t, P):
        u = pushin(t / P['dur'])
        return dict(cam=lerp3((-230, 95, -230), (-150, 58, -150), u), alvo=lerp3((0, 22, 0), (0, 16, 0), u), fov=40, placar=1)
    def p_aereo(t, T, P): return placa(P, T)[0]
    plano('cn_aereo', 0.6 + D['nar1'] + 0.4, 'noite', p_aereo, c3='campnou', cam=j_aereo)
    pal = FALAS3['nar2']['palavras']; s_e = next(p['s'] for p in pal if p['w'].lower() == 'e')
    diz('nar2', 0.15)
    def j_placar(t, P):
        fi = int((P['ini'] + t) * FPS)
        return dict(cam=der3(P, t, (40, 32, 0), (115, 43, 0), 0.04), alvo=(115, 43, 0), fov=30, placar=1.0 if (fi // 8) % 2 else 0.55)
    plano('cn_placar', 0.15 + s_e, 'noite', p_aereo, c3='campnou', cam=j_placar)
    # gramado: Neymar anda para o túnel no meio dos jogadores (Barça e Real), cabeça baixa; câmera recua na frente dele (V05)
    EXTRAS = [('fig1', 'barca', -1.9, 1.3, 0.3), ('fig2', 'real', 2.2, -0.6, 1.1), ('fig4', 'real', -3.4, -2.2, 2.0),
              ('fig3', 'barca', 1.4, 2.8, 2.7), ('fig2', 'barca', 3.6, 3.4, 0.8), ('fig1', 'real', -2.6, 4.6, 1.6)]
    def caminho(t, P): u = inout(t / P['dur']); return -15.0 - 8.5 * u, u
    def j_campo(t, P):
        z, u = caminho(t, P)
        return dict(cam=(1.7 - 0.5 * u, 1.5, z - 4.4), alvo=(0.1, 1.15, z + 0.4), fov=40, placar=1)
    def p_campo(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t); z, u = caminho(t, P); fase = (P['ini'] + t) * 7.2
        lst = [(z + dz, f, k, dx, ph) for f, k, dx, dz, ph in EXTRAS] + [(z, 'ney', 'barca', 0.0, None)]
        for zz, f, k, x, ph in sorted(lst, key=lambda q: -q[0]):                 # de trás para a frente (a câmera está em -z)
            if f == 'ney':
                boneco(fr, cam, 'ney', 'barca', pose_andar(fase, 0.8), (0, hp('ney', 'barca', 'em_pe') + bob_andar(fase, 0.8), z), 180, T,
                       estado=('expr', 0) if (int(T * 3) % 5 == 0) else None, extra=dict(cabeca=(24, 0)), sombra='projetada')
            else:
                boneco(fr, cam, f, k, pose_andar(fase + ph), (x, hp(f, k, 'em_pe') + bob_andar(fase + ph), zz), 180, T, sombra='projetada')
        return fr
    plano('cn_campo', D['nar2'] - s_e + 1.5, 'noite', p_campo, c3='campnou', cam=j_campo, entrada='radial')
    som('whoosh', -0.2)
    def j_tunel(t, P):
        z = -33.0 - 7.0 * inout(t / P['dur'])                                      # a câmera acompanha (panorâmica V05)
        return dict(cam=(-2.4, 1.5, -42.0), alvo=(-0.9, 1.35, z), fov=34, placar=1)
    def p_tunel(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t); u = inout(t / P['dur']); z = -33.0 - 7.0 * u; fase = (P['ini'] + t) * 6.8
        boneco(fr, cam, 'ney', 'barca', pose_andar(fase, 0.7), (-0.9, hp('ney', 'barca', 'em_pe') + bob_andar(fase, 0.7), z), 180, T,
               estado=('expr', 0) if 1.2 < t < 1.45 else None, extra=dict(cabeca=(20, 0)), sombra='projetada')
        return fr
    plano('cn_tunel', 2.6, 'noite', p_tunel, c3='campnou', cam=j_tunel)
    som('passo', 0.4); som('passo', 0.95); som('passo', 1.5)

    # ============================================================ 2 · VESTIÁRIO
    BANCO_Z = -2.12
    NEY_V = (-0.6, BANCO_Z); MES_V = (0.62, BANCO_Z)
    def ney_banco(fr, cam, T, pose='sentado_pensativo', estado=None, yaw=18, extra=None):
        return boneco(fr, cam, 'ney', 'barca', pose, (NEY_V[0], hp('ney', 'barca', SENT), NEY_V[1]), yaw, T, estado=estado, extra=extra, sombra='sentado')[0]
    def messi_banco(fr, cam, T, estado=None, yaw=-22, extra=None, pose=SENT):
        return boneco(fr, cam, 'messi', 'barca', pose, (MES_V[0], hp('messi', 'barca', SENT), MES_V[1]), yaw, T, estado=estado, extra=extra, sombra='sentado')[0]
    def pesc(quem, pose, raiz, yaw, T, kit='barca'):
        return juntas(quem, kit, pose, raiz, yaw, T)['pescoco']
    NEY_PESC = lambda T: pesc('ney', SENT, (NEY_V[0], hp('ney', 'barca', SENT), NEY_V[1]), 18, T)
    MES_PESC = lambda T: pesc('messi', SENT, (MES_V[0], hp('messi', 'barca', SENT), MES_V[1]), -22, T)
    # 2.1 Messi entra (anda V05) e senta (V17); Neymar no celular
    ENTRA, SENTA = 1.5, 0.7
    diz('m1', ENTRA + SENTA + 0.15)
    def j_v_entra(t, P): return dict(cam=der3(P, t, (0.1, 1.3, 2.4), (0.15, 0.9, -2.2), 0.03), alvo=(0.15, 0.9, -2.2), fov=42)
    def p_v_entra(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        ney_banco(fr, cam, T, 'sentado_pensativo' if t < ENTRA + SENTA + 0.1 else (('sentado_pensativo', SENT, estalo(seg(t, ENTRA + SENTA + 0.1, ENTRA + SENTA + 0.4)))),
                  estado=('expr', 5) if t < ENTRA else None)
        hpe, hps = hp('messi', 'barca', 'em_pe'), hp('messi', 'barca', SENT)
        if t < ENTRA:
            u = inout(t / ENTRA); x = 3.4 + (MES_V[0] - 3.4) * u; fase = t * 7.0
            boneco(fr, cam, 'messi', 'barca', pose_andar(fase, 1 - 0.6 * u), (x, hpe + bob_andar(fase, 1 - u), BANCO_Z + 0.55), -90, T, sombra='projetada')
        else:
            k = lateral(seg(t, ENTRA, ENTRA + SENTA))                            # chega e assenta (V17)
            z = BANCO_Z + 0.55 * (1 - k); y = hpe + (hps - hpe) * k; yaw = -90 + (90 - 22) * k
            boneco(fr, cam, 'messi', 'barca', ('em_pe', SENT, k), (MES_V[0], y, z), yaw, T, sombra='sentado' if k > 0.6 else 'projetada')
        return fr
    plano('v_entra', ENTRA + SENTA + 0.15 + D['m1'] + 0.3, 'vest', p_v_entra, c3='vestiario', cam=j_v_entra, entrada='chicote')
    som('whoosh', -0.12); som('passo', 0.3); som('passo', 0.75); som('passo', 1.2)
    # closes presos no pescoço 3D
    def j_close_ney(t, P, amp=0.03):
        n = NEY_PESC(P['ini'] + t); a = (n[0], n[1] + 0.05, n[2])
        return dict(cam=der3(P, t, (n[0] + 0.85, n[1] + 0.12, n[2] + 1.55), a, amp), alvo=a, fov=34)
    def j_close_mes(t, P, amp=0.03):
        n = MES_PESC(P['ini'] + t); a = (n[0], n[1] + 0.05, n[2])
        return dict(cam=der3(P, t, (n[0] - 0.85, n[1] + 0.12, n[2] + 1.55), a, amp), alvo=a, fov=34)
    def p_close_ney(estado_fora=None, fg=True, treme_t=None):
        def f(t, T, P):
            fr = desfoca(placa(P, T)[0], 5); cam, _ = cam_de(P, t)
            if fg:
                m = MES_PESC(T); E.primeiro_plano(fr, 'messi', 'barca', ponto2d(cam, m)[0], 1500, 2.6, True, blur=12)
            close(fr, cam, 'ney', 'barca', None, T, estado=mesa_estado('ney', T, estado_fora), corpo=(SENT, (NEY_V[0], hp('ney', 'barca', SENT), NEY_V[1]), 18))
            if treme_t is not None:
                dx, dy = E.treme(t, treme_t, 0.4, 12); fr = E.camera(fr, 1.02, dx=dx, dy=dy)
            return fr
        return f
    def p_close_mes(estado_fora=None, fg=True):
        def f(t, T, P):
            fr = desfoca(placa(P, T)[0], 5); cam, _ = cam_de(P, t)
            if fg:
                n = NEY_PESC(T); E.primeiro_plano(fr, 'ney', 'barca', ponto2d(cam, n)[0], 1500, 2.6, False, blur=12)
            close(fr, cam, 'messi', 'barca', None, T, estado=mesa_estado('messi', T, estado_fora), corpo=(SENT, (MES_V[0], hp('messi', 'barca', SENT), MES_V[1]), -22))
            return fr
        return f
    diz('n1', 0.25)
    plano('v_ney_n1', 0.25 + D['n1'] + 0.35, 'vest', p_close_ney(('expr', 5), fg=False), c3='vestiario', cam=j_close_ney)
    diz('m2', 0.15)
    plano('v_mes_m2', 0.15 + D['m2'] + 0.4, 'vest', p_close_mes(('expr', 1)), c3='vestiario', cam=j_close_mes)
    diz('n2', 0.1)
    plano('v_ney_n2', 0.1 + D['n2'] + 0.3, 'vest', p_close_ney(('expr', 2)), c3='vestiario', cam=j_close_ney)
    # 2.5 Tonho ao fundo, crash zoom (V04): finge que não ouviu, passa creme e vira o rosto
    TONHO = (-3.3, -2.75)
    diz('t1', 0.4)
    def j_tonho(t, P):
        n = juntas('tonho', 'barca', 'em_pe', (TONHO[0], hp('tonho', 'barca', 'em_pe'), TONHO[1]), 25, 0)['pescoco']; a = (n[0], n[1] + 0.1, n[2])
        k = eout(seg(t, 0.0, 0.3))
        return dict(cam=(0.4, 1.55, 1.6), alvo=lerp3((-1.4, 1.2, -2.3), a, k), fov=44 - 26 * k)
    def p_tonho(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        boneco(fr, cam, 'tonho', 'barca', ('em_pe', 'mao_na_cabeca', estalo(seg(t, 0.3, 0.6))), (TONHO[0], hp('tonho', 'barca', 'em_pe'), TONHO[1]), 25, T,
               estado=('boca', 'B04') if t < 0.4 else None, flip=t > 0.4 + D['t1'] + 0.1, sombra='projetada')
        return fr
    plano('v_tonho', 0.4 + D['t1'] + 0.6, 'vest', p_tonho, c3='vestiario', cam=j_tonho)
    som('zoom', 0.0)
    diz('m3', 0.15)
    plano('v_mes_m3', 0.15 + D['m3'] + 0.3, 'vest', p_close_mes(), c3='vestiario', cam=lambda t, P: j_close_mes(t, P, -0.03))
    diz('n3', 0.15)
    plano('v_ney_n3', 0.15 + D['n3'] + 0.3, 'vest', p_close_ney(('expr', 1)), c3='vestiario', cam=j_close_ney)
    # 2.8 Messi engasga com a água (tremor CH-C12, borrifo FX)
    diz('m4', 0.75)
    def p_engasga(t, T, P):
        fr = desfoca(placa(P, T)[0], 5); cam, _ = cam_de(P, t); n = MES_PESC(T)
        est = ('boca', 'B05') if t < 0.5 else (('expr', 3) if not E.falando('messi', T) else None)
        close(fr, cam, 'messi', 'barca', None, T, estado=est, corpo=(SENT, (MES_V[0], hp('messi', 'barca', SENT), MES_V[1]), -22))
        (bx, by), _ = cam.proj((n[0] + 0.12, n[1] + 0.22, n[2] + 0.25)); esc = 900 / max(1, cam.proj(n)[1])
        if t < 0.55: E.garrafa(fr, bx + 60, by + 40, -60 - 30 * inout(seg(t, 0, 0.3)))
        if 0.5 <= t < 1.2:                                                       # borrifo: gotas saem com V04 e caem com V08
            d = ImageDraw.Draw(fr, 'RGBA'); r = random.Random(3); k = seg(t, 0.5, 1.2)
            for i in range(22):
                ang = r.uniform(-0.5, 0.6); v = r.uniform(180, 520)
                x = bx + math.cos(ang) * v * eout(k); y = by + math.sin(ang) * v * 0.4 * eout(k) + 260 * ein(k) * r.uniform(0.6, 1.2)
                rr = r.uniform(6, 15) * (1 - 0.5 * k)
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(150, 210, 255, int(230 * (1 - k))), outline=(35, 24, 25, int(255 * (1 - k))), width=2)
        dx, dy = E.treme(t, 0.5, 0.5, 14)
        return E.camera(fr, 1.02, dx=dx, dy=dy)
    plano('v_engasga', 0.75 + D['m4'] + 0.45, 'vest', p_engasga, c3='vestiario', cam=j_close_mes)
    som('cuspe', 0.5)
    # 2.9 dois no banco, deriva afasta
    diz('n4', 0.2); diz('m5', 0.2 + D['n4'] + 0.3)
    def j_dois(t, P): return dict(cam=der3(P, t, (0.0, 1.25, 1.0), (0.0, 1.0, -2.2), 0.04), alvo=(0.0, 1.0, -2.2), fov=36)
    def p_dois(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        ney_banco(fr, cam, T, SENT, estado=mesa_estado('ney', T, ('expr', 1) if t > 0.2 + D['n4'] + D['m5'] else None))
        messi_banco(fr, cam, T, estado=mesa_estado('messi', T, ('expr', 1)))
        return fr
    plano('v_dois', 0.2 + D['n4'] + 0.3 + D['m5'] + 0.6, 'vest', p_dois, c3='vestiario', cam=j_dois)

    # ============================================================ 3 · MANSÃO (noite)
    def j_ma_geral(t, P):
        u = inout(t / P['dur']); return dict(cam=lerp3((-12, 3.3, 24), (-3, 3.0, 23), u), alvo=lerp3((-2, 2.2, 0), (1, 2.0, 0), u), fov=40)
    def p_ma_geral(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        boneco(fr, cam, 'messi', 'casual', 'em_pe', (1.6, hp('messi', 'casual', 'em_pe'), 12.6), 190, T, sombra='projetada')
        return fr
    plano('ma_geral', 3.2, 'casa', p_ma_geral, c3='mansao', cam=j_ma_geral, entrada='radial')
    som('whoosh', -0.2); som('grilos', 0.0)
    diz('m6', 0.4)
    MES_M = (0.25, 7.2)
    def j_ma_messi(t, P):
        n = juntas('messi', 'casual', 'em_pe', (MES_M[0], hp('messi', 'casual', 'em_pe'), MES_M[1]), 180, 0)['pescoco']
        return dict(cam=der3(P, t, (1.05, n[1] + 0.15, MES_M[1] - 2.6), (n[0], n[1] + 0.05, n[2]), 0.03), alvo=(n[0], n[1] + 0.05, n[2]), fov=36)
    def p_ma_messi(t, T, P):
        fr = desfoca(placa(P, T)[0], 3); cam, _ = cam_de(P, t)
        close(fr, cam, 'messi', 'casual', None, T, estado=mesa_estado('messi', T, ('expr', 3) if t < 0.4 else ('expr', 1)), corpo=('em_pe', (MES_M[0], hp('messi', 'casual', 'em_pe'), MES_M[1]), 180))
        return fr
    plano('ma_messi', 0.4 + D['m6'] + 0.4, 'casa', p_ma_messi, c3='mansao', cam=j_ma_messi)
    BOTAO = (1.05, 1.31, 0.26)
    def j_campainha(t, P):
        u = V('V07', t / P['dur'])
        return dict(cam=lerp3((1.62, 1.4, 1.05), (1.38, 1.35, 0.62), u), alvo=BOTAO, fov=28, campainha=1 if t > 0.62 else 0)
    def p_campainha(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        (bx, by), _ = cam.proj(BOTAO)
        k = eout(seg(t, 0.15, 0.62)) * (1 - sai(seg(t, 1.25, 1.6)))                # o dedo chega (V04) e sai (V03)
        if k > 0.01:
            a = E.BRACO[('messi', 'casual', 'aponta')].transpose(Image.FLIP_LEFT_RIGHT)
            esc = 2.3; a = a.resize((int(a.width * esc), int(a.height * esc)), Image.LANCZOS); a = E.ilumina(a)
            px = bx + (1 - k) * 900 - a.width * 0.06; py = by - a.height * 0.14 + (1 - k) * 200
            fr.paste(a, (int(px), int(py)), a)
        return fr
    plano('ma_campainha', 1.8, 'casa', p_campainha, c3='mansao', cam=j_campainha)
    som('campainha', 0.62)
    # 3.4 a porta abre (V04); Neymar de boné e chinelo
    NEY_P = (0.0, 0.12)
    diz('n5', 1.0)
    def j_porta(t, P): return dict(cam=der3(P, t, (0.7, 1.55, 2.75), (0.0, 1.4, 0.0), 0.03), alvo=(0.0, 1.4, 0.0), fov=36, porta=eout(seg(t, 0.25, 0.85)))
    def p_porta(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        if t > 0.6:
            boneco(fr, cam, 'ney', 'casual', ('em_pe', 'bracos_cruzados', estalo(seg(t, 1.0 + D['n5'], 1.0 + D['n5'] + 0.3))),
                   (NEY_P[0], hp('ney', 'casual', 'em_pe'), NEY_P[1]), 8, T, estado=mesa_estado('ney', T, ('expr', 1)), sombra='contato')
        return fr
    plano('ma_porta', 1.0 + D['n5'] + 0.3, 'casa', p_porta, c3='mansao', cam=j_porta)
    som('porta', 0.25)
    diz('m7', 0.2)
    def j_mes_porta(t, P): return dict(cam=der3(P, t, (-0.55, 1.6, 0.25), (0.35, 1.5, 2.0), 0.03), alvo=(0.35, 1.5, 2.0), fov=34)
    def p_mes_porta(t, T, P):
        fr = desfoca(placa(P, T)[0], 2); cam, _ = cam_de(P, t)
        close(fr, cam, 'messi', 'casual', None, T, estado=mesa_estado('messi', T, ('expr', 1)), corpo=('em_pe', (0.35, hp('messi', 'casual', 'em_pe'), 2.0), 185))
        E.primeiro_plano(fr, 'ney', 'casual', 1700, 1350, 2.8, True, blur=14)
        return fr
    plano('ma_mes_porta', 0.2 + D['m7'] + 0.5, 'casa', p_mes_porta, c3='mansao', cam=j_mes_porta)

    # ============================================================ 4 · SALA (sala3d da v2: sofá, TV, videogame)
    sala = lambda **k: (lambda t, T, P: E.sala3d(t, T, P, **k))
    def mexe_jogo(T): td = dois(T); return {'ney': (0, 0.012 * math.sin(td * 7.0)), 'messi': (0, 0.006 * math.sin(td * 5.1))}
    plano('s_costas', 3.4, 'sala_costas', lambda t, T, P: E.sala3d(t, T, P, costas=True, mexe=mexe_jogo(T)), c3='sala', entrada='radial',
          cam3d=lambda t, P: dict(cam=lerp3((0.45, 2.15, 3.9), (0.12, 1.95, 3.0), pushin(t / P['dur'])), alvo=(0, 1.4, -3.5),
                                  fov=50 - 4 * pushin(t / P['dur']), tela='jogo', fg=['sofa']))
    som('whoosh', -0.2); som('controle', 0.4); som('controle', 1.6); som('controle', 2.5)
    CAM_DOIS = lambda t, P: dict(cam=lerp3((-1.75, 1.62, -0.85), (-1.58, 1.6, -0.98), lateral(t / P['dur'])), alvo=(0.1, 0.9, 1.0), fov=38, tela='jogo')
    CAM_NEY = lambda t, P: dict(cam=der3(P, t, (0.15, 1.45, -0.3), (-0.45, 1.2, 1.0), 0.03), alvo=(-0.45, 1.2, 1.0), fov=30, tela='jogo')
    CAM_MES = lambda t, P: dict(cam=der3(P, t, (-0.35, 1.48, -0.35), (0.5, 1.2, 1.0), 0.03), alvo=(0.5, 1.2, 1.0), fov=30, tela='jogo')
    diz('m8', 0.3)
    plano('s_dois', 0.3 + D['m8'] + 0.35, 'sala', lambda t, T, P: E.sala3d(t, T, P, foco=('ney', 'messi'), blur=2, mexe=mexe_jogo(T),
          estados={'ney': mesa_estado('ney', T, ('expr', 1))}), c3='sala', cam3d=CAM_DOIS)
    diz('n6', 0.2)
    plano('s_ney', 0.2 + D['n6'] + 0.35, 'sala', lambda t, T, P: E.sala3d(t, T, P, foco=('ney',), blur=6, estados={'ney': mesa_estado('ney', T, ('expr', 5))}),
          c3='sala', cam3d=CAM_NEY)
    diz('m9', 0.2)
    plano('s_mes', 0.2 + D['m9'] + 0.4, 'sala', lambda t, T, P: E.sala3d(t, T, P, foco=('messi',), blur=6, estados={'messi': mesa_estado('messi', T, ('expr', 1))}),
          c3='sala', cam3d=CAM_MES)
    diz('n7', 0.15)
    plano('s_ney2', 0.15 + D['n7'] + 0.35, 'sala', lambda t, T, P: E.sala3d(t, T, P, foco=('ney',), blur=6,
          poses={'ney': (SENT, dict(braco_e=(6, 22), antebraco_e=(-88, 40), braco_d=(6, 22), antebraco_d=(-92, 46)))}), c3='sala', cam3d=CAM_NEY)
    diz('m10', 0.9)
    plano('s_mes2', 0.9 + D['m10'] + 0.4, 'sala', lambda t, T, P: E.sala3d(t, T, P, foco=('messi',), blur=6,
          estados={'messi': ('expr', 0) if t < 0.8 else mesa_estado('messi', T, ('expr', 5))}), c3='sala', cam3d=CAM_MES)
    diz('n8', 0.2)
    plano('s_ney3', 0.2 + D['n8'] + 0.4, 'sala', lambda t, T, P: E.sala3d(t, T, P, foco=('ney',), blur=6, estados={'ney': mesa_estado('ney', T, ('expr', 1))}),
          c3='sala', cam3d=CAM_NEY)
    diz('m11', 0.25); g12 = 0.25 + D['m11'] + 0.9; diz('m12', g12 + 0.5)
    def p_s_gol(t, T, P):
        ney = ('expr', 3) if t > g12 else ('expr', 5)
        return E.sala3d(t, T, P, foco=('ney', 'messi'), blur=2, estados={'ney': ney, 'messi': mesa_estado('messi', T, ('expr', 1))},
                        mexe={'messi': (0, 0.015 * abs(math.sin(t * 14)) if g12 - 0.3 < t < g12 + 0.4 else 0), 'ney': (0, 0)})
    plano('s_gol', g12 + 0.5 + D['m12'] + 0.3, 'sala', p_s_gol, c3='sala',
          cam3d=lambda t, P: dict(cam=lerp3((1.8, 1.66, -0.9), (1.65, 1.62, -1.0), lateral(t / P['dur'])), alvo=(-0.1, 0.85, 1.0), fov=40,
                                  tela='jogo', tv=1.6 if g12 < t < g12 + 0.5 else 1.0))
    som('gol', g12)
    plano('s_tv', 2.0, 'sala_costas', lambda t, T, P: E.sala3d(t, T, P, costas=True, mexe={'ney': (0, 0), 'messi': (0, 0)}), c3='sala',
          cam3d=lambda t, P: dict(cam=lerp3((0.0, 1.85, 2.9), (0.0, 1.75, 2.2), pushin(t / P['dur'])), alvo=(0, 1.6, -3.5),
                                  fov=40 - 6 * pushin(t / P['dur']), tela='gameover', tv=1.3, fg=['sofa']))
    som('gameover', 0.1)
    def p_riso(t, T, P):
        return E.sala3d(t, T, P, foco=('ney', 'messi'), blur=2, estados={'messi': ('expr', 4), 'ney': ('expr', 4) if t > 0.5 else ('expr', 2)},
                        mexe={'ney': (0, 0.014 * abs(math.sin(t * 12)) if t > 0.5 else 0), 'messi': (0, 0.01 * abs(math.sin(t * 10 + 1)))},
                        poses={'ney': ('sentado_largado', None, SENT, V('V17', seg(t, 0.1, 0.7)))})
    plano('s_riso', 2.4, 'sala', p_riso, c3='sala', cam3d=CAM_DOIS)
    som('risada', 0.5)

    # ============================================================ 5 · CT (dia)
    def ney_ct(t, P, z0, z1, x0, x1):
        u = inout(t / P['dur']); return x0 + (x1 - x0) * u, z0 + (z1 - z0) * u
    def j_ct_chega(t, P):
        x, z = ney_ct(t, P, -6.0, 0.5, -7.5, -3.0)
        return dict(cam=(x + 3.4, 1.6, z + 5.2), alvo=(x, 1.3, z), fov=38)
    def p_ct_chega(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t); x, z = ney_ct(t, P, -6.0, 0.5, -7.5, -3.0); fase = T * 6.6
        yaw = math.degrees(math.atan2(4.5, 6.5))
        boneco(fr, cam, 'ney', 'barca', pose_andar(fase), (x, hp('ney', 'barca', 'em_pe') + bob_andar(fase), z), yaw, T, sombra='projetada')
        return fr
    plano('ct_chega', 3.0, 'ct', p_ct_chega, c3='ct', cam=j_ct_chega, entrada='chicote')
    som('whoosh', -0.12); som('apito_curto', 0.8)
    TON = (-0.4, 3.2); F3 = (0.55, 3.35)
    diz('t2', 0.5)
    def j_cochicho(t, P): return dict(cam=der3(P, t, (0.6, 1.5, 6.4), (0.05, 1.35, 3.25), 0.03), alvo=(0.05, 1.35, 3.25), fov=34)
    def p_cochicho(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        boneco(fr, cam, 'fig3', 'barca', ('em_pe', 'alonga', inout(0.5 + 0.5 * math.sin(T * 1.3))), (F3[0], hp('fig3', 'barca', 'em_pe'), F3[1]), -30, T, sombra='projetada')
        k = estalo(seg(t, 0.2, 0.45))                                            # cutuca o colega (V10) e fala de lado
        boneco(fr, cam, 'tonho', 'barca', ('em_pe', 'apontando', k * 0.6), (TON[0], hp('tonho', 'barca', 'em_pe'), TON[1]), 35, T,
               estado=None if E.falando('tonho', T) else ('boca', 'B09'), sombra='projetada')
        return fr
    plano('ct_cochicho', 0.5 + D['t2'] + 0.35, 'ct', p_cochicho, c3='ct', cam=j_cochicho)
    diz('j1', 0.25)
    def j_ney_passa(t, P):
        x = -1.6 + 1.3 * inout(t / P['dur'])
        return dict(cam=(x + 1.9, 1.55, 1.2), alvo=(x, 1.45, 3.6), fov=32)
    def p_ney_passa(t, T, P):
        fr = desfoca(placa(P, T)[0], 4); cam, _ = cam_de(P, t); x = -1.6 + 1.3 * inout(t / P['dur'])
        fase = T * 6.6
        close(fr, cam, 'ney', 'barca', None, T, estado=('expr', 1), corpo=(pose_andar(fase, 0.6), (x, hp('ney', 'barca', 'em_pe') + bob_andar(fase, 0.6), 3.6), 160))
        return fr
    plano('ct_ney_passa', 0.25 + D['j1'] + 0.4, 'ct', p_ney_passa, c3='ct', cam=j_ney_passa)
    # 5.3 rondo: o Neymar dá uma caneta (bola V08 entre as pernas, rebote V09); travelling V17
    RONDO = [('fig1', 'barca', 1.6, 0.4, -100), ('fig2', 'barca', 0.2, -1.4, -10), ('tonho', 'barca', -1.3, 0.1, 80), ('fig4', 'barca', 0.4, 1.7, 170)]
    diz('t3', 2.0)
    def j_rondo(t, P):
        u = lateral(t / P['dur']); return dict(cam=lerp3((-3.4, 1.7, 5.6), (-1.6, 1.6, 5.9), u), alvo=lerp3((0.2, 0.9, 0.0), (0.8, 0.9, 0.2), u), fov=40)
    def p_rondo(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        lst = RONDO + [('ney', 'barca', 0.1, 0.2, 60)]
        for f, k, x, z, yaw in sorted(lst, key=lambda q: q[3]):
            ex = ('em_pe', 'apontando', 0.3 * (0.5 + 0.5 * math.sin(T * 2 + x))) if f != 'ney' else (('em_pe', pose_andar(T * 5, 0.4), 0.5))
            boneco(fr, cam, f, k, ex, (x, hp(f, k, 'em_pe'), z), yaw, T, estado=('expr', 1) if f == 'ney' else None, sombra='projetada')
        # bola: do pé do Neymar, passa entre as pernas do fig1 (V08), quica do outro lado (V09)
        a, b, c = np.array((0.35, 0.11, 0.3)), np.array((1.6, 0.11, 0.4)), np.array((2.7, 0.11, 0.55))
        if t < 0.6: p = a
        elif t < 1.0: p = a + (b - a) * ein(seg(t, 0.6, 1.0))
        else: p = b + (c - b) * V('V09', seg(t, 1.0, 1.8)); p = p + [0, 0.35 * math.sin(math.pi * seg(t, 1.0, 1.5)), 0]
        (bx, by), z = cam.proj(p); (_, ty), _ = cam.proj(p + [0, 0.22, 0]); r = max(4, (by - ty) / 2)
        d = ImageDraw.Draw(fr); d.ellipse([bx - r, by - r, bx + r, by + r], fill=(250, 250, 250), outline=(35, 24, 25), width=max(2, int(r / 6)))
        d.ellipse([bx - r * 0.35, by - r * 0.35, bx + r * 0.35, by + r * 0.35], fill=(40, 60, 140))
        contato(fr, cam, [(p[0], 0, p[2])], 90, 0.12)
        return fr
    plano('ct_rondo', 2.0 + D['t3'] + 0.4, 'ct', p_rondo, c3='ct', cam=j_rondo)
    som('chute', 0.6); som('risada', 1.1)
    # 5.4 o técnico (cara séria, apito), crash zoom (V04) no "colete"
    TEC = (-3.0, -5.2)
    pal = FALAS3['l1']['palavras']; c_col = next(p['s'] for p in pal if p['w'].lower().startswith('con'))
    diz('l1', 0.6)
    import luis                                                                # técnico = Luis Enrique da biblioteca de treinadores
    def tec_fala(T): return luis.figura(E.boca('tecnico', T))
    def j_tec(t, P):
        k = eout(seg(t, 0.6 + c_col - 0.1, 0.6 + c_col + 0.2)); a = (TEC[0], 1.62, TEC[1])
        return dict(cam=der3(P, t, (-2.4, 1.6, -1.6), a, 0.03), alvo=a, fov=34 - 16 * k)
    def p_tec(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        em_pe(fr, cam, tec_fala(T), (TEC[0], 0, TEC[1]), alt=1.95, rot=0.5 * math.sin(dois(t) * 2.4))
        E.tarja(fr, 'LUIS ENRIQUE', 'Técnico do Barcelona', t - 0.3)
        return fr
    plano('ct_tecnico', 0.6 + D['l1'] + 0.35, 'ct', p_tec, c3='ct', cam=j_tec)
    som('apito', 0.0); som('zoom', 0.6 + c_col - 0.1)
    diz('n9', 0.15)
    def j_ct_ney(t, P):
        n = juntas('ney', 'barca', 'em_pe', (-2.6, hp('ney', 'barca', 'em_pe'), -2.0), 200, 0)['pescoco']; a = (n[0], n[1] + 0.06, n[2])
        return dict(cam=der3(P, t, (n[0] - 0.4, n[1] + 0.12, n[2] - 1.6), a, 0.03), alvo=a, fov=32)    # deriva CH-C02 (V05), nunca congelada
    def p_ct_ney(t, T, P):
        fr = desfoca(placa(P, T)[0], 5); cam, _ = cam_de(P, t)
        close(fr, cam, 'ney', 'barca', None, T, estado=mesa_estado('ney', T, ('expr', 2)), corpo=('em_pe', (-2.6, hp('ney', 'barca', 'em_pe'), -2.0), 200))
        dx, dy = E.treme(t, 0.15, 0.45, 14)
        return E.camera(fr, 1.03, dx=dx, dy=dy)
    plano('ct_ney_n9', 0.15 + D['n9'] + 0.35, 'ct', p_ct_ney, c3='ct', cam=j_ct_ney)
    diz('l2', 0.35)
    def p_tec2(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        sobe = 0.05 * estalo(seg(t, 0.1, 0.35)) * (1 - estalo(seg(t, 0.75, 1.0)))      # dá de ombros (V10 sobe e desce)
        em_pe(fr, cam, tec_fala(T), (TEC[0], 0, TEC[1]), alt=1.95, sobe=sobe)
        return fr
    plano('ct_tecnico2', 0.35 + D['l2'] + 0.5, 'ct', p_tec2, c3='ct',
          cam=lambda t, P: dict(cam=der3(P, t, (-2.1, 1.65, -2.4), (TEC[0], 1.5, TEC[1]), 0.04), alvo=(TEC[0], 1.5, TEC[1]), fov=36))

    # ============================================================ 6 · DESPEDIDA (portão do CT)
    def ney_sai(t, P): u = inout(t / P['dur']); return -44.0 + 3.6 * u
    def mochila(fr, cam, jun, lado='d'):
        (px, py), _ = cam.proj(jun['pulso_' + lado]); (qx, qy), _ = cam.proj(np.array(jun['pulso_' + lado]) + [0, -0.45, 0])
        h = max(10, qy - py); w = h * 0.8
        d = ImageDraw.Draw(fr); d.rounded_rectangle([px - w / 2, py + h * 0.1, px + w / 2, py + h], radius=w * 0.25, fill=(32, 52, 110), outline=(35, 24, 25), width=max(2, int(w / 14)))
        d.rounded_rectangle([px - w * 0.35, py + h * 0.55, px + w * 0.35, py + h * 0.9], radius=w * 0.12, fill=(44, 70, 140), outline=(35, 24, 25), width=max(2, int(w / 18)))
        d.arc([px - w * 0.25, py - h * 0.05, px + w * 0.25, py + h * 0.3], 180, 360, fill=(35, 24, 25), width=max(2, int(w / 12)))
    def j_de_sai(t, P):
        z = ney_sai(t, P); return dict(cam=(-23.6, 1.6, -35.8), alvo=(-26.0, 1.3, z), fov=34)
    def p_de_sai(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t); z = ney_sai(t, P); fase = T * 6.2
        jun, _ = boneco(fr, cam, 'ney', 'casual', pose_andar(fase, 0.8), (-26.0, hp('ney', 'casual', 'em_pe') + bob_andar(fase, 0.8), z), 0, T,
                        estado=('expr', 5), extra=dict(cabeca=(12, 0)), sombra='projetada')
        mochila(fr, cam, jun)
        return fr
    plano('de_sai', 3.0, 'ct', p_de_sai, c3='ct', cam=j_de_sai)
    NEY_A = (-26.0, -40.35); MES_A = (-25.15, -40.1)
    diz('m13', 1.3)
    def j_abraco(t, P): return dict(cam=der3(P, t, (-25.4, 1.6, -36.3), (-25.6, 1.35, -40.2), 0.04), alvo=(-25.6, 1.35, -40.2), fov=34)
    def p_abraco(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        # abraço de lado, os dois de frente para a câmera (recorte 2D nunca de perfil: de lado ele achata e quebra).
        # Chegam um no outro (V17), o Neymar passa o braço por cima do ombro do Messi, cabeças encostam.
        k = lateral(seg(t, 0.2, 1.0))
        nx = -26.15 + 0.26 * k; mx = -25.0 - 0.2 * k
        mes = dict(B.POSES['em_pe']); mes.update(cabeca=(4, -8 * k), braco_e=(10 + 60 * k, -15 * k), antebraco_e=(10 + 70 * k, -10 * k))
        ney = dict(B.POSES['em_pe']); ney.update(cabeca=(6, 9 * k), braco_d=(7 + 90 * k, -6 * k), antebraco_d=(4 + 84 * k, -14 * k))
        boneco(fr, cam, 'messi', 'barca', mes, (mx, hp('messi', 'barca', 'em_pe'), MES_A[1]), -14 * k, T,
               estado=mesa_estado('messi', T, ('expr', 0) if t > 1.0 else None), sombra='projetada')
        boneco(fr, cam, 'ney', 'casual', ney, (nx, hp('ney', 'casual', 'em_pe'), NEY_A[1] + 0.12), 14 * k, T,
               estado=('expr', 5) if t > 1.0 else None, sombra='projetada')
        return fr
    plano('de_abraco', 1.3 + D['m13'] + 0.8, 'ct', p_abraco, c3='ct', cam=j_abraco)
    diz('m14', 1.4)
    def j_mes_so(t, P):
        n = juntas('messi', 'barca', 'em_pe', (MES_A[0], hp('messi', 'barca', 'em_pe'), MES_A[1]), -20, 0)['pescoco']; a = (n[0], n[1] + 0.05, n[2])
        return dict(cam=der3(P, t, (n[0] + 0.5, n[1] + 0.1, n[2] + 1.9), a, 0.03), alvo=a, fov=34)
    def p_mes_so(t, T, P):
        fr = desfoca(placa(P, T)[0], 4); cam, _ = cam_de(P, t)
        x = -26.3 - 3.0 * sai(seg(t, 0.0, 1.6)); fase = T * 6.2                     # o Neymar sai de quadro andando (saída V03)
        if t < 1.4:
            jun, _ = boneco(fr, cam, 'ney', 'casual', pose_andar(fase, 0.8), (x, hp('ney', 'casual', 'em_pe') + bob_andar(fase, 0.8), -41.2), -90, T, sombra='projetada')
            mochila(fr, cam, jun, 'e')
        close(fr, cam, 'messi', 'barca', None, T, estado=('expr', 5) if t < 1.4 else mesa_estado('messi', T, ('expr', 5)), flip=False if t < 1.2 else None, corpo=('em_pe', (MES_A[0], hp('messi', 'barca', 'em_pe'), MES_A[1]), -20))
        return fr
    plano('de_mes_so', 1.4 + D['m14'] + 1.0, 'ct', p_mes_so, c3='ct', cam=j_mes_so)

    # ============================================================ 7 · PARIS (fim de tarde)
    CARRO_V = 9.0                                                                # m/s, cruzeiro (V12 é permitido para veículos)
    T_PA = [None]
    def carro_x(T): return -40.0 + CARRO_V * (T - T_PA[0])
    diz('nar3', 0.5)
    def j_estrada(t, P):
        x = carro_x(P['ini'] + t); u = lateral(t / P['dur'])
        return dict(cam=(x + 6.0 - 4.0 * u, 1.4, 11.5), alvo=(x + 1.0, 2.5, -2.0), fov=42, carro=x)
    T_PA[0] = E.T0[0]
    plano('pa_estrada', 0.5 + D['nar3'] + 0.9, 'paris', lambda t, T, P: placa(P, T)[0], c3='paris', cam=j_estrada, entrada='radial')
    som('whoosh', -0.2); som('motor', 0.0)
    diz('mo1', 0.6)
    def j_dentro(t, P):
        x = carro_x(P['ini'] + t)
        return dict(cam=(x + 0.55, 1.33, 3.32), alvo=(x - 0.95, 1.22, 2.55), fov=50, carro=x)
    def p_dentro(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t); x = carro_x(T)
        bal = 0.006 * math.sin(T * 11)                                           # sentado de verdade no banco de trás, virado para a câmera
        close(fr, cam, 'ney', 'casual', None, T, estado=('expr', 1) if t > 0.6 + D['mo1'] else ('boca', 'B01'),
              corpo=(SENT, (x - 0.98, 0.72 + bal, 2.6), 72))
        return fr
    plano('pa_dentro', 0.6 + D['mo1'] + 0.9, 'paris', p_dentro, c3='paris', cam=j_dentro)
    def j_janela(t, P):
        x = carro_x(P['ini'] + t); return dict(cam=(x - 0.6, 1.3, 3.25), alvo=(x + 30, 30, -150), fov=48, carro=x)
    plano('pa_janela', 2.2, 'paris', lambda t, T, P: placa(P, T)[0], c3='paris', cam=j_janela)

    # ============================================================ 8 · PSG
    PALCO = (0.0, 0.6, -0.6)
    def camisa10(fr, cam, jun):
        (ax, ay), _ = cam.proj(jun['pulso_e']); (bx, by), _ = cam.proj(jun['pulso_d'])
        w = abs(bx - ax) * 1.15; c = CAMISA_PSG.resize((max(4, int(w)), max(4, int(w * CAMISA_PSG.height / CAMISA_PSG.width))), Image.LANCZOS)
        c = E.ilumina(c); fr.paste(c, (int((ax + bx) / 2 - c.width / 2), int(min(ay, by) - c.height * 0.98)), c)
    def j_psg(t, P):
        u = pushin(t / P['dur'])
        return dict(cam=lerp3((0, 13, 34), (0, 3.6, 9.5), u), alvo=lerp3((0, 4, -2), (0, 2.6, -1), u), fov=44, confete=t * 0.35, flash=t)
    def p_psg(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        jun, _ = boneco(fr, cam, 'ney', 'psg', ('em_pe', 'segura_camisa', back(seg(t, 0.6, 1.1))), (PALCO[0], PALCO[1] + hp('ney', 'psg', 'em_pe'), PALCO[2]), 0, T,
                        estado=('boca', 'SORRI'), chao=PALCO[1], sombra='projetada')
        if t > 0.6: camisa10(fr, cam, jun)
        E.flashes_foto(fr, T, 0.8)
        return fr
    plano('psg_estadio', 4.2, 'estadio_psg', p_psg, c3='psg', cam=j_psg, entrada='flash')
    som('flash', 0.0); som('torcida', 0.0); som('fotos', 0.6)
    def j_palco(t, P): return dict(cam=der3(P, t, (1.6, 2.3, 4.6), (0, 2.2, -0.6), 0.04), alvo=(0, 2.2, -0.6), fov=34, confete=1.5 + t * 0.35, flash=10 + t)
    def p_palco(t, T, P):
        fr = placa(P, T)[0]; cam, _ = cam_de(P, t)
        jun, _ = boneco(fr, cam, 'ney', 'psg', 'segura_camisa', (PALCO[0], PALCO[1] + hp('ney', 'psg', 'em_pe'), PALCO[2]), 10, T,
                        estado=('expr', 4), chao=PALCO[1], sombra='projetada')
        camisa10(fr, cam, jun); E.flashes_foto(fr, T, 1.0)
        return fr
    plano('psg_palco', 2.2, 'estadio_psg', p_palco, c3='psg', cam=j_palco)
    som('fotos', 0.2)
    # coletiva: o cartola fala sobre o cheque gigante (inserto), repórter de costas (OTS), close com tarja
    diz('c1', 0.3)
    def p_cheque(t, T, P):
        fr = E.fundo('cheque'); E.flashes_foto(fr, T, 0.6); return E.camera(fr, E.deriva(P, t, 1.0, 0.08), 1100, 560)
    plano('pr_cheque', 0.3 + D['c1'] + 0.4, 'colet', p_cheque, entrada='flash')
    som('flash', 0.0); som('fotos', 0.2)
    NEY_PR = (500.0, -2.62)
    def ney_mesa(fr, cam, T, estado):
        return boneco(fr, cam, 'ney', 'psg', SENT, (NEY_PR[0], hp('ney', 'psg', SENT), NEY_PR[1]), 0, T, estado=estado, sombra='sentado', flip=False)
    diz('re1', 0.25)
    def j_ots(t, P): return dict(cam=der3(P, t, (500.7, 1.42, 3.4), (500.0, 1.25, -2.4), 0.03), alvo=(500.0, 1.25, -2.4), fov=34, fg=['mesa'], flash=t)
    def p_ots(t, T, P):
        bg, fg = placa(P, T); cam, _ = cam_de(P, t)
        ney_mesa(bg, cam, T, ('boca', 'SORRI'))
        if fg: bg.paste(fg, (0, 0), fg)
        lay = Image.new('RGBA', bg.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)                  # nucas dos repórteres (CH-C10)
        for x, c in ((260, (40, 30, 30)), (700, (90, 60, 40)), (1500, (30, 24, 24)), (1800, (60, 40, 30))):
            dl.ellipse([x - 170, 760, x + 170, 1160], fill=c + (255,)); dl.rectangle([x - 260, 1000, x + 260, 1100], fill=(50, 56, 80, 255))
        dl.line([(1240, 1080), (1120, 820)], fill=(30, 30, 30, 255), width=22); dl.ellipse([1080, 760, 1170, 850], fill=(40, 40, 46, 255))
        lay = lay.filter(ImageFilter.GaussianBlur(14)); bg.paste(lay, (0, 0), lay)
        return bg
    plano('pr_ots', 0.25 + D['re1'] + 0.35, 'colet', p_ots, c3='psg', cam=j_ots)
    diz('n10', 0.2)
    def j_pr_ney(t, P):
        n = juntas('ney', 'psg', SENT, (NEY_PR[0], hp('ney', 'psg', SENT), NEY_PR[1]), 0, 0)['pescoco']; a = (n[0] + 0.05, n[1] + 0.02, n[2])
        return dict(cam=der3(P, t, (n[0] + 0.45, n[1] + 0.42, n[2] + 2.3), a, 0.04), alvo=a, fov=30, fg=['mesa'], flash=t)
    def p_pr_ney(t, T, P):
        bg, fg = placa(P, T); bg = desfoca(bg, 4); cam, _ = cam_de(P, t)
        close(bg, cam, 'ney', 'psg', None, T, estado=mesa_estado('ney', T, ('boca', 'SORRI')), flip=False, corpo=(SENT, (NEY_PR[0], hp('ney', 'psg', SENT), NEY_PR[1]), 0))
        if fg: bg.paste(fg, (0, 0), fg)
        E.flashes_foto(bg, T, 0.5); E.tarja(bg, 'NEYMAR JR', 'Paris Saint-Germain', t - 0.4, dur=3.4)
        return bg
    plano('pr_ney', 0.2 + D['n10'] + 0.5, 'colet', p_pr_ney, c3='psg', cam=j_pr_ney)
    som('fotos', 0.4)
    def p_cel(t, T, P):
        fr = E.fundo('cel3'); return E.camera(fr, 1.0 + 0.05 * V('V07', t / P['dur']), 960, 500)          # close V07, sem balanço de mão (11-curvas: não se aplica no Champions)
    plano('pr_cel', 3.0, 'colet', p_cel)
    som('plim', 0.3)
    def p_final(t, T, P):                                                           # olha o celular, depois a câmera; parada e crash zoom
        bg, fg = placa(P, T); bg = desfoca(bg, 4); cam, _ = cam_de(P, t)
        close(bg, cam, 'ney', 'psg', None, T, estado=('expr', 3) if t > 0.5 else ('expr', 1), flip=t < 0.5, mexe=0.2, corpo=(SENT, (NEY_PR[0], hp('ney', 'psg', SENT), NEY_PR[1]), 0))
        if fg: bg.paste(fg, (0, 0), fg)
        return E.camera(bg, 1.0 + 0.3 * eout(seg(t, 0.5, 0.75)), 960, 420)
    plano('pr_final', 2.2, 'colet', p_final, c3='psg', cam=j_pr_ney)
    som('zoom', 0.5)
    def p_logo(t, T, P): return E.flash(C.logo(t), 1 - V('V09', seg(t, 0, 0.35)))
    plano('logo', 4.0, 'logo', p_logo)
    som('logo', 0.0)

FALAS3 = FALAS3
CAMISA_PSG = Image.open(os.path.join(RAIZ, 'cenas3d', 'tex', 'camisa_psg.png')).convert('RGBA')
montar()
E.DUR = E.T0[0]; DUR = E.DUR
# gestos nas palavras de ênfase (troca de pose V10 com antecipação, antebraço V11 atrasado 2 quadros)
GDEF3 = [('m1', 'qué', 'palma', 1.3), ('n3', 'paris', 'aponta', 1.2), ('n3', 'duzentos', 'palma', 1.6), ('m3', 'adónde', 'palma', 1.4),
         ('n4', 'aqui', 'palma', 1.3), ('m5', 'esta', 'aponta', 1.4), ('n6', 'amo', 'palma', 1.4), ('n6', 'problema', 'palma', 1.6),
         ('m9', 'lateral', 'aponta', 1.3), ('n7', 'protagonista', 'aponta', 1.5), ('m11', 'estoy', 'palma', 1.5), ('m13', 'sol', 'palma', 1.4),
         ('n10', 'capa', 'aponta', 1.3)]
for cod, pref, pose, dur in GDEF3:
    f = next(x for x in E.FALANDO if x.cod == cod); pal = FALAS3[cod]['palavras']
    i = next(k for k, p in enumerate(pal) if p['w'].lower().strip('¿?¡!.,').startswith(pref))
    t0 = f.t0 + pal[i]['s'] - 0.15; E.GESTOS.append((f.quem, t0, t0 + dur, pose))
E.LEGENDA.clear(); E.LEGENDA.update({c: f['texto'] for c, f in FALAS3.items()})
E.LEGENDA.update({
 'm1': 'O que foi, Ney? Parece que você perdeu sozinho.', 'm2': 'Sair do chuveiro? Você nem entrou.',
 'm3': 'E vai pra onde? Ganhar menos que aqui?', 'm4': 'Duzentos e vinte... o quê?!',
 'm5': 'Hoje à noite eu passo na sua casa. E prepara o videogame, que hoje eu te ganho.',
 'm6': 'Com essa casa, até eu pedia aumento.', 'm7': 'Pausou porque tava perdendo.',
 'm8': 'Tá. Me conta sério. Por que você quer ir?', 'm9': 'Aqui todo mundo tem problema. Eu peço um lateral faz dez anos.',
 'm10': 'E já decidiu?', 'm11': 'Vai. Se é o que você quer, tô com você.', 'm12': 'E gol. Você já tá jogando que nem um do PSG.',
 'l1': 'Neymar! Hoje você treina... com o colete do reserva!', 'l2': 'Calma. Em Paris você vai ser titular... da coletiva.',
 'm13': 'Vai procurar o seu próprio sol, Ney.', 'm14': 'E me devolve o controle do Play.',
 'mo1': 'Senhor, aqui em Paris o sol aparece duas vezes por ano.', 'c1': 'Bem-vindo, meu investimento mais caro... ahn... minha estrela!'})

# ------------------------------------------------------------------ placas 3D: jobs por cena
def jobs():
    por = {}
    for P in E.PLANOS:
        if 'c3' not in P: continue
        fn = P.get('cam') or P.get('cam3d')
        for fi in range(math.ceil(P['ini'] * FPS - 1e-9), math.ceil((P['ini'] + P['dur']) * FPS - 1e-9)):
            t = fi / FPS - P['ini']; j = dict(fn(t, P)); j['id'] = f'f{fi:05d}'
            j['cam'] = [float(v) for v in j['cam']]; j['alvo'] = [float(v) for v in j['alvo']]
            if P['c3'] == 'sala':
                j['tv'] = j.get('tv', 1.0) * (0.85 + 0.15 * math.sin(fi * 0.9) * math.sin(fi * 0.37)); j['ancoras'] = E.ASSENTO
            if P['c3'] == 'mansao' and 'porta' not in j: j['porta'] = 1.0 if P['nome'] in ('ma_mes_porta',) else 0.0
            por.setdefault(P['c3'], []).append(j)
    for c, js in por.items():
        os.makedirs(os.path.join(PL3, c), exist_ok=True)
        json.dump(js, open(os.path.join(PL3, c, 'jobs.json'), 'w'))
        print(c, len(js))
    # fundo do celular (coletiva)
    json.dump([dict(id='cel_fundo', cam=[500.3, 1.4, 2.6], alvo=[500, 1.3, -2.4], fov=40, fg=[])], open(os.path.join(PL3, 'psg', 'jobs_extra.json'), 'w'))

def prepara():
    E.CACHE.clear()
    E.BG['cheque'] = C.cheque()
    f = os.path.join(PL3, 'psg_extra', 'cel_fundo_bg.png')
    fundo = Image.open(f).convert('RGB') if os.path.exists(f) else Image.new('RGB', (1920, 1080), (20, 40, 110))
    E.BG['cel3'] = C.celular(fundo, ['Suerte, Ney.', 'Pero la tapa\nsigue siendo mía. ★'], 'Leo')
    E.PLACAS = os.path.join(PL3, 'sala'); E.ANC.clear()

# ------------------------------------------------------------------ som: trilha da v3 e efeitos novos
import trilha
trilha.NIVELADA = True
# trilha e efeitos: kit próprio da biblioteca (biblioteca-champions/som, sons sintetizados por nós, 12-som-efeitos-e-musica)
SOM = os.path.join(RAIZ, '..', '..', 'biblioteca-champions', 'som')
_KIT = {}
def kit(nome):
    if nome not in _KIT:
        import wave, glob
        f = glob.glob(os.path.join(SOM, '*', nome + '*.wav'))[0]; w = wave.open(f)
        _KIT[nome] = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; w.close()
    return _KIT[nome]
def rms_db(x): return 20 * np.log10(max(1e-9, float(np.sqrt(np.mean(x ** 2)))))
def nivel(x, db): return x * 10 ** ((db - rms_db(x)) / 20)
def gera3(planos, dur):
    """CH-SOM: troca de trilha = troca de cena (começa no corte de entrada, para no corte de saída), rampas de 0,3 s (V05),
    ferrão (M09) para fechar a piada. Níveis da tabela CH-SOM-MIX (o ducking sob a voz é feito no ep.audio)."""
    SR = trilha.SR; n = int(dur * SR) + SR; mus = np.zeros(n); amb = np.zeros(n)
    P = {p['nome']: (p['ini'], p['ini'] + p['dur']) for p in planos}
    ini = lambda k: P[k][0]; fim = lambda k: P[k][1]
    def rampa(m, r):
        u = np.clip(np.arange(m) / max(1, r), 0, 1); return np.array([V('V05', x) for x in u[:r]] + [1.0] * (m - r)) if r < m else np.array([V('V05', x) for x in u])
    def trecho(nome, a, z, db=-25, ofs=0.0):
        x = nivel(kit(nome), db); i, j = int(a * SR), int(z * SR); m = j - i
        if m <= 0: return
        k0 = int(ofs * SR) % len(x); y = np.tile(x, m // len(x) + 3)[k0:k0 + m]
        r = int(0.3 * SR); e = np.minimum(rampa(m, r), rampa(m, r)[::-1]); mus[i:j] += y * e
    def ferrao(nome, t, db=-19):
        x = nivel(kit('CH-SOM-M09_sting_' + nome), db); i = int(t * SR); mus[i:i + len(x)] += x[:n - i]
    trecho('CH-SOM-M02', 0, ini('cn_placar'), -24); trecho('CH-SOM-M01', ini('cn_placar') - 0.3, fim('cn_placar'), -20)
    trecho('CH-SOM-M05', ini('cn_campo'), fim('cn_tunel'), -25)                                   # drama falso: a saída de cabeça baixa
    trecho('CH-SOM-M03', ini('v_entra'), ini('v_engasga') + 0.5, -26)                            # bastidor
    ferrao('impacto', ini('v_engasga') + 0.5)
    trecho('CH-SOM-M03', ini('v_dois'), fim('v_dois'), -26, 3.0)
    trecho('CH-SOM-M04', ini('ma_geral'), ini('ma_porta'), -26)                                  # mansão: turma
    ferrao('dundun', ini('ma_porta') + 0.25)
    trecho('CH-SOM-M03', ini('ma_mes_porta'), fim('ma_mes_porta'), -26, 1.5)
    trecho('CH-SOM-M04', ini('s_costas'), ini('s_ney'), -25, 6.0)                                # videogame
    trecho('CH-SOM-M05', ini('s_ney'), ini('s_gol'), -27)                                        # a conversa séria
    trecho('CH-SOM-M04', ini('s_gol'), ini('s_tv'), -26, 10.0)
    ferrao('trombone_triste', ini('s_tv') + 0.1)
    trecho('CH-SOM-M04', ini('s_riso'), fim('s_riso'), -24, 2.0)
    trecho('CH-SOM-M07', ini('ct_chega'), ini('ct_tecnico'), -26)                                # treino
    ferrao('impacto', ini('ct_tecnico') + 0.5)
    trecho('CH-SOM-M03', ini('ct_ney_n9'), fim('ct_tecnico2'), -26, 4.0)
    ferrao('boing', fim('ct_tecnico2') - 0.6, -21)
    trecho('CH-SOM-M05', ini('de_sai'), fim('de_mes_so'), -25, 4.0)                              # despedida
    trecho('CH-SOM-M03', ini('pa_estrada'), fim('pa_janela'), -26, 2.0)
    trecho('CH-SOM-M06', ini('psg_estadio'), ini('pr_cheque'), -21)                              # entrada triunfal
    trecho('CH-SOM-M08', ini('pr_cheque'), ini('pr_cel'), -27)
    trecho('CH-SOM-M05', ini('pr_cel'), fim('pr_cel'), -25, 8.0)
    ferrao('dundun', ini('pr_final') + 0.5)
    ferrao('vinheta', ini('logo'), -18); trecho('CH-SOM-M01', ini('logo') + 0.4, fim('logo'), -18, 8.0)
    for (a, z, tipo) in ((0, fim('cn_tunel'), 'torcida'), (ini('v_entra'), fim('v_dois'), 'vest'), (ini('ma_geral'), fim('s_riso'), 'casa'),
                         (ini('ct_chega'), fim('de_mes_so'), 'treino'), (ini('pa_estrada'), fim('pa_janela'), 'paris'), (ini('psg_estadio'), fim('pr_final'), 'colet')):
        trilha.ambiente(amb, a, z, tipo)
    return mus[:int(dur * SR)], amb[:int(dur * SR)]
# efeitos do kit no lugar dos sintetizados antigos (o ep.audio pula 'kit:'; efeitos_novos mistura no nível CH-SOM-MIX)
TROCA_FX = {'whoosh': 'CH-SOM-FX14', 'cuspe': 'CH-SOM-FX13', 'risada': 'CH-SOM-FX10', 'porta': 'CH-SOM-FX09'}
def efeitos_novos():
    """Sons que o motor da v2 não tem: somados por cima do mix (campainha desafinada, gol, porta, cuspe, grilos, controle, risada)."""
    import wave
    w = wave.open(os.path.join(AUD3, 'mix.wav')); SR = w.getframerate(); mix = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; w.close()
    mix = mix.copy(); rng = np.random.default_rng(7)
    def env(m, a, d): tt = np.arange(m) / SR; return np.minimum(1, tt / max(a, 1e-4)) * np.exp(-tt * d)
    def tom(f, m): return np.sin(2 * np.pi * f * np.arange(m) / SR)
    def filtro(x, k): return np.convolve(x, np.ones(k) / k, 'same')
    for tipo, q in E.SFX:
        i = int(max(0, q) * SR)
        if tipo.startswith('kit:'):
            x = nivel(kit(tipo[4:]), -21); mix[i:i + len(x)] += x[:len(mix) - i]; continue
        if tipo == 'campainha':                                     # começo do hino do Barça, desafinado de propósito
            notas = [(392, .22), (392, .22), (440, .22), (494, .45), (440, .22), (392, .22), (523, .6)]; x = np.zeros(0)
            for k, (f, d) in enumerate(notas):
                m = int(d * SR); x = np.r_[x, (tom(f * (1.035 if k % 3 == 1 else 0.97), m) + 0.4 * tom(f * 2.01, m)) * env(m, 0.005, 3.5) * 0.16]
        elif tipo == 'gol':
            m = int(1.6 * SR); tt = np.arange(m) / SR
            x = filtro(rng.standard_normal(m), 30) * 0.5 * np.minimum(1, tt * 4) * np.exp(-tt * 1.2) + np.sign(tom(233, m)) * 0.05 * (tt < 0.7)
        elif tipo == 'porta':
            m = int(0.7 * SR); tt = np.arange(m) / SR; x = tom(180 + 120 * tt, m) * 0.06 * np.sin(np.pi * tt / 0.7) + filtro(rng.standard_normal(m), 60) * 0.05
        elif tipo == 'cuspe':
            m = int(0.45 * SR); x = filtro(rng.standard_normal(m), 3) * env(m, 0.005, 9) * 0.35
        elif tipo == 'grilos':
            m = int(3.2 * SR); tt = np.arange(m) / SR; x = tom(4300, m) * (np.sin(2 * np.pi * 26 * tt) > 0.6) * (np.sin(2 * np.pi * 1.4 * tt) > 0) * 0.03
        elif tipo == 'controle':
            x = np.zeros(int(0.5 * SR))
            for k in range(4):
                j = int(rng.uniform(0, 0.4) * SR); mm = int(0.02 * SR); x[j:j + mm] += filtro(rng.standard_normal(mm), 2) * 0.18
        elif tipo == 'risada':
            m = int(1.4 * SR); tt = np.arange(m) / SR; x = filtro(rng.standard_normal(m), 25) * (0.5 + 0.5 * np.sin(2 * np.pi * 5 * tt)) * np.exp(-tt * 1.5) * 0.22
        else: continue
        mix[i:i + len(x)] += x[:len(mix) - i]
    mix *= 0.89 / max(1e-6, np.abs(mix).max())
    w = wave.open(os.path.join(AUD3, 'mix.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()

if __name__ == '__main__':
    from multiprocessing import Pool
    N = int(round(DUR * FPS))
    print('planos', len(E.PLANOS), 'duração', round(DUR, 2), 's', 'quadros', N)
    json.dump([{'plano': p['nome'], 'inicio': round(p['ini'], 3), 'dur': round(p['dur'], 3)} for p in E.PLANOS],
              open(os.path.join(AUD3, 'linha_do_tempo.json'), 'w'), ensure_ascii=False, indent=1)
    if sys.argv[1:] == ['jobs']: jobs(); raise SystemExit
    if sys.argv[1:2] == ['refaz']:                       # python3 ep3.py refaz plano1,plano2 → jobs só desses planos (placas3/<cena>/refaz.json)
        jobs(); nomes = sys.argv[2].split(','); por = {}
        for P in E.PLANOS:
            if P['nome'] in nomes:
                a, b = math.ceil(P['ini'] * FPS - 1e-9), math.ceil((P['ini'] + P['dur']) * FPS - 1e-9)
                js = [j for j in json.load(open(os.path.join(PL3, P['c3'], 'jobs.json'))) if a <= int(j['id'][1:]) < b]
                por.setdefault(P['c3'], []).extend(js)
        for c, js in por.items(): json.dump(js, open(os.path.join(PL3, c, 'refaz.json'), 'w')); print('refaz', c, len(js))
        raise SystemExit
    E.SFX[:] = [('kit:' + TROCA_FX[t] if t in TROCA_FX else t, q) for t, q in E.SFX]
    if sys.argv[1:] == ['audio']: trilha.gera = gera3; E.audio(); efeitos_novos(); print('mix ok'); raise SystemExit
    prepara(); os.makedirs(E.SAIDA, exist_ok=True)
    if len(sys.argv) > 1:
        alvo = [int(p['ini'] * FPS + p['dur'] * FPS * 0.6) for p in E.PLANOS] if sys.argv[1] == 'planos' else [int(a) for a in sys.argv[1].split(',')]
        with Pool(4) as p: p.map(E.trabalho, alvo)
        print('amostras', alvo); raise SystemExit
    trilha.gera = gera3; E.audio(); efeitos_novos()
    with Pool(4) as p:
        for k, _ in enumerate(p.imap_unordered(E.trabalho, range(N), chunksize=6)):
            if k % 200 == 0: print(k, '/', N, flush=True)
