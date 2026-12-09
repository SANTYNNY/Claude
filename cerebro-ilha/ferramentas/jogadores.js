// Gerador de jogadores-caricatura no traço "Ilha" (2D chapado, contorno preto, rosto de quinas).
// Uso como biblioteca (Node ou navegador):  svgJogador(spec, {expr:'EI02'})  /  svgRosto(spec, 'EI07')
// Uso pela linha de comando (gera as fichas e a folha do elenco):
//   node ferramentas/jogadores.js 2-personagens/jogadores/jogadores.json 2-personagens/jogadores
// Regras do traço: ver 2-personagens/02-personagens.md (contorno #000, 1 tom por área, sem sombra).

const OL = '#0A0505';                 // contorno (preto puro medido: #000–#0A0505)
const BOCA = '#6C0505', LINGUA = '#F27EA2', DENTE = '#FFFFFF';
const PELES = {
  'PELE-CLARA': '#F6C388', 'PELE-ROSADA': '#F6D2A9', 'PELE-MORENA-CLARA': '#D49464',
  'PELE-MORENA': '#C77D47', 'PELE-MARROM': '#AA6745', 'PELE-MARROM-ESCURA': '#7B5402', 'PELE-MARROM-ESCURA-QUENTE': '#74472B',
};

// ---------- expressões (códigos de 03-expressoes.md) ----------
const EXPR = {
  EI01: { olho: 'ponto', sob: 'relaxada', boca: 'linha' },
  EI02: { olho: 'ponto', sob: 'ironia', boca: 'sorriso' },
  EI04: { olho: 'semi', sob: 'ironia', boca: 'lado' },
  EI05: { olho: 'semi', sob: 'reta', boca: 'torta' },
  EI07: { olho: 'pequeno', sob: 'raiva', boca: 'grito' },
  EI09: { olho: 'arregalado', sob: 'alta', boca: 'o' },
  EI12: { olho: 'fechado-dor', sob: 'alta', boca: 'grito' },
  EI18: { olho: 'ponto', sob: 'ironia', boca: 'torta' },
  EI20: { olho: 'feliz', sob: 'alta', boca: 'riso' },
};

function r(n) { return Math.round(n * 10) / 10; }

// Cabeça: caixa do rosto (hx,hy,W,H). u,v em unidades da caixa; v=0 é o topo da testa.
function cabeca(sp, hx, hy, W, H, exprCod) {
  const e = EXPR[exprCod] || EXPR.EI01;
  const P = (u, v) => `${r(hx + u * W)},${r(hy + v * H)}`;
  const poly = (pts) => 'M' + pts.map(([u, v]) => P(u, v)).join(' L') + ' Z';
  const sw = r(W * 0.036), swi = r(W * 0.024);
  const pele = PELES[sp.pele] || sp.pele;
  const cab = sp.cabelo || {};
  const out = [];
  const fill = (d, c, w = sw) => out.push(`<path d="${d}" fill="${c}" stroke="${OL}" stroke-width="${w}" stroke-linejoin="round"/>`);
  const line = (d, w = swi, c = OL) => out.push(`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`);

  // queixo
  const J = {
    quadrado: [[1.0, 0.84], [0.84, 1.04], [0.42, 1.04], [0.05, 0.86]],
    pontudo: [[0.97, 0.78], [0.66, 1.09], [0.66, 1.09], [0.10, 0.84]],
    largo: [[1.05, 0.86], [0.86, 1.03], [0.34, 1.03], [0.0, 0.88]],
    medio: [[0.99, 0.82], [0.76, 1.06], [0.52, 1.06], [0.07, 0.85]],
  }[sp.queixo || 'medio'];

  // 1) cabelo de trás (cabelo longo, coque, black power)
  for (const c of (cab.tras || [])) fill(desenhoCabelo(c, P, poly), c.cor || cab.cor);
  // 2) pescoço
  fill(poly([[0.36, 0.78], [0.64, 0.84], [0.63, 1.16], [0.37, 1.16]]), pele);
  // 3) orelha (lado esquerdo: o rosto olha levemente para a direita)
  fill(`M${P(0.0, 0.40)} Q${P(-0.17 * (sp.orelha || 1), 0.38)} ${P(-0.13 * (sp.orelha || 1), 0.56)} Q${P(-0.10, 0.68)} ${P(0.02, 0.64)} Z`, pele);
  line(`M${P(-0.04, 0.46)} Q${P(-0.10, 0.48)} ${P(-0.06, 0.58)}`, swi * 0.8);
  // 4) rosto: domo do crânio + mandíbula de quinas
  const d = `M${P(J[3][0], J[3][1])} L${P(-0.05, 0.50)} L${P(-0.04, 0.30)} Q${P(-0.06, -0.24)} ${P(0.46, -0.27)} Q${P(1.06, -0.26)} ${P(1.07, 0.30)} L${P(1.10, 0.52)} L${P(J[0][0], J[0][1])} L${P(J[1][0], J[1][1])} L${P(J[2][0], J[2][1])} Z`;
  fill(d, pele);
  // 5) barba (forma chapada de 2º tom, como a barba por fazer do apresentador)
  if (sp.barba) {
    const b = sp.barba;
    const cor = b.cor;
    if (b.tipo === 'rala') {
      const pts = [[-0.04, 0.55], [0.08, 0.80], [0.36, 0.95], [0.82, 0.95], [1.0, 0.72], [1.09, 0.55], [J[0][0], J[0][1]], [J[1][0], J[1][1]], [J[2][0], J[2][1]], [J[3][0], J[3][1]]];
      out.push(`<path d="${poly(pts)}" fill="${cor}" stroke="none"/>`);
    } else if (b.tipo === 'cheia' || b.tipo === 'por-fazer') {
      const top = b.tipo === 'cheia' ? 0.52 : 0.62;
      const pts = [[-0.02, 0.46], [0.06, top], [0.2, top + 0.1], [0.36, 0.72], [0.6, 0.70], [0.84, 0.72], [0.98, top + 0.02],
        [1.05, 0.5], [J[0][0], J[0][1]], [J[1][0], J[1][1] + (b.tipo === 'cheia' ? 0.06 : 0)], [J[2][0], J[2][1] + (b.tipo === 'cheia' ? 0.06 : 0)], [J[3][0], J[3][1]]];
      out.push(`<path d="${poly(pts)}" fill="${cor}" stroke="${b.tipo === 'cheia' ? OL : 'none'}" stroke-width="${swi}" stroke-linejoin="round"/>`);
    }
    if (b.tipo === 'cavanhaque' || b.tipo === 'rala') {
      out.push(`<path d="${poly([[0.46, 0.88], [0.74, 0.88], [0.70, 1.0], [0.52, 1.0]])}" fill="${cor}" stroke="none"/>`);
    }
    if (b.bigode) out.push(`<path d="${poly([[0.44, 0.72], [0.60, 0.69], [0.78, 0.72], [0.80, 0.77], [0.60, 0.745], [0.42, 0.77]])}" fill="${cor}" stroke="${b.tipo === 'cheia' ? OL : 'none'}" stroke-width="${swi * 0.7}"/>`);
  }
  // 6) sardas
  if (sp.sardas) for (const [u, v] of [[0.30, 0.58], [0.36, 0.62], [0.42, 0.57], [0.78, 0.58], [0.84, 0.62], [0.88, 0.57]])
    out.push(`<circle cx="${P(u, v).split(',')[0]}" cy="${P(u, v).split(',')[1]}" r="${r(W * 0.011)}" fill="#B8703A"/>`);

  // 7) olhos
  const olhos = [[0.40, 0.47], [0.76, 0.47]];
  const rx = W * 0.034, ry = H * 0.058;
  for (const [u, v] of olhos) {
    const [x, y] = [hx + u * W, hy + v * H];
    if (e.olho === 'ponto' || e.olho === 'pequeno') {
      const k = e.olho === 'pequeno' ? 0.7 : 1;
      out.push(`<ellipse cx="${r(x)}" cy="${r(y)}" rx="${r(rx * k)}" ry="${r(ry * k)}" fill="${OL}"/>`);
    } else if (e.olho === 'semi') {
      out.push(`<path d="M${r(x - rx)},${r(y - ry * 0.1)} A${r(rx)},${r(ry)} 0 0 0 ${r(x + rx)},${r(y - ry * 0.1)} Z" fill="${OL}"/>`);
      line(`M${r(x - rx * 2.2)},${r(y - ry * 0.25)} L${r(x + rx * 2.2)},${r(y - ry * 0.05)}`, swi);
    } else if (e.olho === 'arregalado') {
      out.push(`<ellipse cx="${r(x)}" cy="${r(y)}" rx="${r(rx * 2.6)}" ry="${r(ry * 1.7)}" fill="#FFFFFF" stroke="${OL}" stroke-width="${swi}"/>`);
      out.push(`<ellipse cx="${r(x + rx * 0.3)}" cy="${r(y)}" rx="${r(rx * 0.6)}" ry="${r(ry * 0.55)}" fill="${OL}"/>`);
    } else if (e.olho === 'feliz') {
      line(`M${r(x - rx * 2)},${r(y + ry * 0.4)} Q${r(x)},${r(y - ry * 1.6)} ${r(x + rx * 2)},${r(y + ry * 0.4)}`, swi * 1.2);
    } else if (e.olho === 'fechado-dor') {
      const s = u < 0.5 ? 1 : -1;
      line(`M${r(x - s * rx * 2)},${r(y - ry)} L${r(x + s * rx * 1.6)},${r(y)} L${r(x - s * rx * 2)},${r(y + ry)}`, swi * 1.2);
    }
  }
  // 8) sobrancelhas (traço grosso: carrega a expressão)
  const sc = sp.sobrancelha || OL;
  const sws = r(H * 0.05);
  const S = {
    relaxada: [[[0.30, 0.355], [0.40, 0.335], [0.50, 0.35]], [[0.67, 0.35], [0.77, 0.335], [0.87, 0.36]]],
    reta: [[[0.30, 0.37], [0.40, 0.37], [0.50, 0.37]], [[0.67, 0.37], [0.77, 0.37], [0.87, 0.37]]],
    ironia: [[[0.30, 0.36], [0.40, 0.345], [0.50, 0.37]], [[0.67, 0.30], [0.77, 0.25], [0.87, 0.28]]],
    raiva: [[[0.29, 0.31], [0.40, 0.35], [0.51, 0.41]], [[0.66, 0.41], [0.77, 0.35], [0.88, 0.31]]],
    alta: [[[0.29, 0.30], [0.40, 0.24], [0.50, 0.28]], [[0.67, 0.28], [0.77, 0.24], [0.88, 0.30]]],
  }[e.sob];
  for (const [a, b, c] of S) line(`M${P(...a)} Q${P(...b)} ${P(...c)}`, sws, sc);
  // 9) nariz em "L"
  const nz = sp.nariz || 1;
  line(`M${P(0.64, 0.50)} L${P(0.69, 0.50 + 0.15 * nz)} L${P(0.60, 0.52 + 0.15 * nz)}`);
  // 10) boca
  const mx = hx + 0.60 * W, my = hy + 0.82 * H, mw = W * 0.44;
  const dentesGrandes = sp.dentes === 'grandes', separados = sp.dentes === 'separados';
  const gap = (x0, y0, y1) => separados ? line(`M${r(x0)},${r(y0)} L${r(x0)},${r(y1)}`, swi * 0.8) : 0;
  if (e.boca === 'linha') {
    line(`M${r(mx - mw * 0.4)},${r(my)} Q${r(mx)},${r(my + H * 0.025)} ${r(mx + mw * 0.45)},${r(my - H * 0.01)}`);
    if (dentesGrandes) fill(`M${r(mx - mw * 0.25)},${r(my + H * 0.005)} L${r(mx + mw * 0.25)},${r(my + H * 0.01)} L${r(mx + mw * 0.2)},${r(my + H * 0.06)} L${r(mx - mw * 0.2)},${r(my + H * 0.055)} Z`, DENTE, swi);
  } else if (e.boca === 'sorriso' || e.boca === 'riso') {
    const fundo = e.boca === 'riso' ? 0.22 : (dentesGrandes ? 0.16 : 0.13);
    const w = e.boca === 'riso' || dentesGrandes ? mw * 1.15 : mw;
    const dd = `M${r(mx - w / 2)},${r(my - H * 0.04)} Q${r(mx)},${r(my + H * 0.02)} ${r(mx + w / 2)},${r(my - H * 0.06)} Q${r(mx + w * 0.1)},${r(my + H * fundo)} ${r(mx - w / 2)},${r(my - H * 0.04)} Z`;
    if (e.boca === 'riso') {
      fill(dd, BOCA);
      out.push(`<ellipse cx="${r(mx)}" cy="${r(my + H * 0.10)}" rx="${r(w * 0.2)}" ry="${r(H * 0.04)}" fill="${LINGUA}"/>`);
      fill(`M${r(mx - w * 0.42)},${r(my - H * 0.03)} Q${r(mx)},${r(my + H * 0.025)} ${r(mx + w * 0.44)},${r(my - H * 0.05)} L${r(mx + w * 0.36)},${r(my + H * 0.0)} Q${r(mx)},${r(my + H * 0.06)} ${r(mx - w * 0.36)},${r(my + H * 0.01)} Z`, DENTE, swi);
      gap(mx, my - H * 0.0, my + H * 0.045);
      line(dd.replace(/ Z$/, ''), sw);
    } else {
      fill(dd, DENTE);
      gap(mx, my - H * 0.01, my + H * 0.07);
      if (dentesGrandes) for (const k of [-0.18, 0.0, 0.18]) line(`M${r(mx + w * k)},${r(my - H * 0.01)} L${r(mx + w * k)},${r(my + H * 0.06)}`, swi * 0.6);
    }
  } else if (e.boca === 'lado') {
    fill(`M${r(mx - mw * 0.25)},${r(my)} Q${r(mx + mw * 0.1)},${r(my + H * 0.03)} ${r(mx + mw * 0.5)},${r(my - H * 0.07)} Q${r(mx + mw * 0.25)},${r(my + H * 0.09)} ${r(mx - mw * 0.25)},${r(my)} Z`, DENTE, swi);
  } else if (e.boca === 'torta') {
    line(`M${r(mx - mw * 0.35)},${r(my + H * 0.02)} Q${r(mx)},${r(my - H * 0.02)} ${r(mx + mw * 0.4)},${r(my - H * 0.04)}`);
  } else if (e.boca === 'o') {
    fill(`M${r(mx)},${r(my - H * 0.035)} a${r(W * 0.045)},${r(H * 0.05)} 0 1 0 0.1,0 Z`, BOCA, swi);
  } else if (e.boca === 'grito') {
    const w = mw * 1.2;
    const dd = `M${r(mx - w / 2)},${r(my - H * 0.05)} L${r(mx + w / 2)},${r(my - H * 0.06)} Q${r(mx + w * 0.42)},${r(my + H * 0.2)} ${r(mx)},${r(my + H * 0.2)} Q${r(mx - w * 0.45)},${r(my + H * 0.18)} ${r(mx - w / 2)},${r(my - H * 0.05)} Z`;
    fill(dd, BOCA);
    out.push(`<ellipse cx="${r(mx)}" cy="${r(my + H * 0.15)}" rx="${r(w * 0.24)}" ry="${r(H * 0.045)}" fill="${LINGUA}"/>`);
    fill(`M${r(mx - w * 0.44)},${r(my - H * 0.045)} L${r(mx + w * 0.44)},${r(my - H * 0.055)} L${r(mx + w * 0.40)},${r(my - H * 0.005)} L${r(mx - w * 0.40)},${r(my + H * 0.005)} Z`, DENTE, swi * 0.8);
    gap(mx, my - H * 0.05, my);
    line(dd.replace(/ Z$/, ''), sw);
  }
  // 11) cabelo da frente
  for (const c of (cab.frente || [])) fill(desenhoCabelo(c, P, poly), c.cor || cab.cor);
  for (const c of (cab.linhas || [])) line('M' + c.map(([u, v]) => P(u, v)).join(' L'), swi * 0.8);
  // 12) acessórios da cabeça (faixa de cabelo)
  if (sp.faixa) fill(poly(sp.faixa.pts), sp.faixa.cor);
  return out.join('\n');
}

// Peça de cabelo: {pts:[[u,v],...]} polígono; {bolhas:[[u,v,raio],...]} nuvem de cachos; {coque:[u,v,raio]}
function desenhoCabelo(c, P, poly) {
  if (c.pts) return poly(c.pts);
  if (c.circ) { const [u, v, rr] = c.circ; const [x, y] = P(u, v).split(',').map(Number); const [x2] = P(u + rr, v).split(',').map(Number); const R = x2 - x; return `M${x - R},${y} a${R},${R} 0 1 0 ${2 * R},0 a${R},${R} 0 1 0 ${-2 * R},0 Z`; }
  if (c.bolhas) {
    // contorno ondulado em volta de um polígono: cada vértice vira um arco de "cacho"
    const pts = c.bolhas;
    let d = 'M' + P(pts[0][0], pts[0][1]);
    for (let i = 1; i <= pts.length; i++) {
      const [u, v] = pts[i % pts.length];
      const [x, y] = P(u, v).split(',').map(Number);
      const [x0, y0] = P(...pts[i - 1]).split(',').map(Number);
      const R = Math.hypot(x - x0, y - y0) * (c.onda || 0.62);
      d += ` A${r(R)},${r(R)} 0 0 1 ${r(x)},${r(y)}`;
    }
    return d + ' Z';
  }
  return '';
}

// ---------- corpo inteiro (de frente, uniforme de seleção sem escudo nem patrocínio) ----------
function svgJogador(sp, opt = {}) {
  const W = 130, H = 150;
  const cx = 300, hy = opt.hy || 110, hx = cx - W / 2;
  const hf = sp.altura || 1, sf = sp.ombro || 1.75, af = sp.braco || 1;
  const sw = r(W * 0.036);
  const pele = PELES[sp.pele] || sp.pele;
  const k = sp.uniforme;
  const y0 = hy + 1.12 * H, T = 1.28 * H * hf, Sh = 0.55 * H, L = 2.35 * H * hf;
  const yc = y0 + T, ys = yc + Sh, footY = ys + L;
  const sh = sf * W / 2, wb = 0.47 * W * (sp.cintura || 1);
  const out = [];
  const fill = (d, c, w = sw) => out.push(`<path d="${d}" fill="${c}" stroke="${OL}" stroke-width="${w}" stroke-linejoin="round"/>`);
  const membro = (pts, larg, cor) => {
    const d = 'M' + pts.map(([x, y]) => `${r(x)},${r(y)}`).join(' L');
    out.push(`<path d="${d}" fill="none" stroke="${OL}" stroke-width="${r(larg + 2 * sw)}" stroke-linecap="round" stroke-linejoin="round"/>`);
    out.push(`<path d="${d}" fill="none" stroke="${cor}" stroke-width="${r(larg)}" stroke-linecap="round" stroke-linejoin="round"/>`);
  };
  const id = 'c' + Math.random().toString(36).slice(2, 8);

  // pernas e meiões
  const aw = 0.11 * W * af, lw = 0.13 * W * af;
  for (const s of [-1, 1]) {
    const xh = cx + s * 0.26 * W, xa = cx + s * 0.30 * W;
    membro([[xh, ys - 10], [xa, footY - 0.12 * H]], lw, pele);
    const yt = footY - 0.12 * H - 0.95 * H * hf;
    fill(`M${r(xa - s * 0 - 0.10 * W + s * (-0.0) * W)},${r(yt)} L${r(xa + 0.10 * W)},${r(yt)} L${r(xa + 0.09 * W)},${r(footY - 0.1 * H)} L${r(xa - 0.09 * W)},${r(footY - 0.1 * H)} Z`, k.meiao);
    if (k.meiaoFaixa) fill(`M${r(xa - 0.10 * W)},${r(yt + 0.06 * H)} L${r(xa + 0.10 * W)},${r(yt + 0.06 * H)} L${r(xa + 0.10 * W)},${r(yt + 0.13 * H)} L${r(xa - 0.10 * W)},${r(yt + 0.13 * H)} Z`, k.meiaoFaixa, sw * 0.6);
    // chuteira (grande e chapada, aponta para fora) com travas
    const fx = xa, fy = footY;
    const ch = `M${r(fx - s * 0.11 * W)},${r(fy - 0.16 * H)} L${r(fx + s * 0.10 * W)},${r(fy - 0.17 * H)} Q${r(fx + s * 0.42 * W)},${r(fy - 0.12 * H)} ${r(fx + s * 0.46 * W)},${r(fy - 0.02 * H)} L${r(fx - s * 0.14 * W)},${r(fy)} Z`;
    for (const t of [-0.08, 0.12, 0.32]) fill(`M${r(fx + s * t * W)},${r(fy - 0.01 * H)} l${r(s * 0.07 * W)},0 l0,${r(0.045 * H)} l${r(-s * 0.07 * W)},0 Z`, OL, 1);
    fill(ch, k.chuteira);
    if (k.chuteiraRisco) out.push(`<path d="M${r(fx + s * 0.05 * W)},${r(fy - 0.09 * H)} L${r(fx + s * 0.32 * W)},${r(fy - 0.07 * H)}" stroke="${k.chuteiraRisco}" stroke-width="${r(sw * 1.4)}" stroke-linecap="round"/>`);
  }
  // calção
  fill(`M${r(cx - wb - 0.02 * W)},${r(yc - 6)} L${r(cx + wb + 0.02 * W)},${r(yc - 6)} L${r(cx + 0.56 * W)},${r(ys)} L${r(cx + 0.05 * W)},${r(ys)} L${r(cx)},${r(yc + 0.32 * H)} L${r(cx - 0.05 * W)},${r(ys)} L${r(cx - 0.56 * W)},${r(ys)} Z`, k.calcao);
  // braços (atrás da manga), mãos angulosas
  const maos = [];
  for (const s of [-1, 1]) {
    const x0 = cx + s * (sh - 0.02 * W), yA = y0 + 0.50 * H;
    const el = [cx + s * (sh + 0.10 * W), y0 + T * 0.80];
    const mao = [cx + s * (sh + 0.04 * W), yc + 0.62 * H];
    const cor = (sp.tatuagem === 'braco-esq' && s === 1) || (sp.tatuagem === 'bracos') ? sp.corTatuagem : pele;
    membro([[x0, yA], el, mao], aw, cor);
    if (cor !== pele) for (let i = 0; i < 4; i++) { const t = 0.2 + i * 0.2; const px = x0 + (mao[0] - x0) * t, py = yA + (mao[1] - yA) * t; out.push(`<path d="M${r(px - aw * 0.4)},${r(py)} q${r(aw * 0.4)},${r(-aw * 0.5)} ${r(aw * 0.8)},0" stroke="${OL}" stroke-width="1.6" fill="none"/>`); }
    maos.push([mao, s]);
  }
  for (const [[mx, my], s] of maos) fill(`M${r(mx - 0.08 * W)},${r(my - 0.06 * H)} L${r(mx + 0.08 * W)},${r(my - 0.06 * H)} L${r(mx + 0.09 * W)},${r(my + 0.07 * H)} L${r(mx + s * 0.02 * W)},${r(my + 0.13 * H)} L${r(mx - 0.09 * W)},${r(my + 0.07 * H)} Z`, pele);
  // camisa (tronco em trapézio + mangas)
  const tronco = `M${r(cx - sh + 0.06 * W)},${r(y0 + 0.02 * H)} L${r(cx + sh - 0.06 * W)},${r(y0 + 0.02 * H)} Q${r(cx + sh)},${r(y0 + 0.04 * H)} ${r(cx + sh)},${r(y0 + 0.16 * H)} L${r(cx + wb)},${r(yc)} L${r(cx - wb)},${r(yc)} L${r(cx - sh)},${r(y0 + 0.16 * H)} Q${r(cx - sh)},${r(y0 + 0.04 * H)} ${r(cx - sh + 0.06 * W)},${r(y0 + 0.02 * H)} Z`;
  for (const s of [-1, 1]) {
    const m = `M${r(cx + s * (sh - 0.05 * W))},${r(y0 + 0.03 * H)} L${r(cx + s * (sh + 0.17 * W))},${r(y0 + 0.50 * H)} L${r(cx + s * (sh - 0.05 * W))},${r(y0 + 0.60 * H)} L${r(cx + s * (sh - 0.14 * W))},${r(y0 + 0.25 * H)} Z`;
    fill(m, k.manga || k.camisa);
    if (k.punho) out.push(`<path d="M${r(cx + s * (sh + 0.15 * W))},${r(y0 + 0.48 * H)} L${r(cx + s * (sh - 0.04 * W))},${r(y0 + 0.57 * H)}" stroke="${k.punho}" stroke-width="${r(sw * 1.6)}" stroke-linecap="butt"/>`);
  }
  fill(tronco, k.camisa);
  if (k.padrao) {
    out.push(`<clipPath id="${id}"><path d="${tronco}"/></clipPath><g clip-path="url(#${id})">`);
    if (k.padrao === 'listras') for (let x = cx - sh - 0.11 * W; x < cx + sh; x += 0.44 * W) out.push(`<rect x="${r(x)}" y="${r(y0)}" width="${r(0.22 * W)}" height="${r(T + 10)}" fill="${k.cor2}"/>`);
    if (k.padrao === 'xadrez') for (let i = 0, y = y0 - 4; y < yc; y += 0.2 * W, i++) for (let j = 0, x = cx - sh; x < cx + sh; x += 0.2 * W, j++) if ((i + j) % 2) out.push(`<rect x="${r(x)}" y="${r(y)}" width="${r(0.2 * W)}" height="${r(0.2 * W)}" fill="${k.cor2}"/>`);
    if (k.padrao === 'faixa') out.push(`<rect x="${r(cx - sh)}" y="${r(y0 + 0.36 * H)}" width="${r(2 * sh)}" height="${r(0.16 * H)}" fill="${k.cor2}"/>`);
    out.push(`</g>`);
    out.push(`<path d="${tronco}" fill="none" stroke="${OL}" stroke-width="${sw}" stroke-linejoin="round"/>`);
  }
  // gola em V
  out.push(`<path d="M${r(cx - 0.19 * W)},${r(y0 + 0.01 * H)} L${r(cx)},${r(y0 + 0.24 * H)} L${r(cx + 0.19 * W)},${r(y0 + 0.01 * H)}" fill="none" stroke="${OL}" stroke-width="${r(sw * 3.4)}" stroke-linejoin="round"/>`);
  out.push(`<path d="M${r(cx - 0.19 * W)},${r(y0 + 0.01 * H)} L${r(cx)},${r(y0 + 0.24 * H)} L${r(cx + 0.19 * W)},${r(y0 + 0.01 * H)}" fill="none" stroke="${k.gola}" stroke-width="${r(sw * 1.6)}" stroke-linejoin="round"/>`);
  out.push(`<path d="M${r(cx - 0.13 * W)},${r(y0 + 0.0 * H)} L${r(cx)},${r(y0 + 0.16 * H)} L${r(cx + 0.13 * W)},${r(y0)} Z" fill="${pele}" stroke="none"/>`);
  // número (frente, grande para leitura de longe)
  out.push(`<text x="${cx}" y="${r(y0 + 0.92 * H)}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="bold" font-size="${r(0.62 * H)}" fill="${k.numero}" stroke="${OL}" stroke-width="${r(sw * 0.9)}" paint-order="stroke" stroke-linejoin="round">${sp.numero}</text>`);
  // cabeça
  out.push(cabeca(sp, hx, hy, W, H, opt.expr || sp.assinatura || 'EI01'));
  // bola (OBJ: branca, gomos pretos)
  if (opt.bola !== false) {
    const bx = cx + 0.95 * W, by = footY - 0.24 * W, R = 0.24 * W;
    out.push(`<circle cx="${r(bx)}" cy="${r(by)}" r="${r(R)}" fill="#FFFFFF" stroke="${OL}" stroke-width="${sw}"/>`);
    const pent = (x, y, s) => 'M' + [0, 1, 2, 3, 4].map(i => { const a = -Math.PI / 2 + i * 2 * Math.PI / 5; return `${r(x + s * Math.cos(a))},${r(y + s * Math.sin(a))}`; }).join(' L') + ' Z';
    out.push(`<path d="${pent(bx, by, R * 0.34)}" fill="${OL}"/>`);
    for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * 2 * Math.PI / 5; out.push(`<path d="M${r(bx + R * 0.34 * Math.cos(a))},${r(by + R * 0.34 * Math.sin(a))} L${r(bx + R * 0.95 * Math.cos(a))},${r(by + R * 0.95 * Math.sin(a))}" stroke="${OL}" stroke-width="2"/>`); }
  }
  return { svg: out.join('\n'), altura: footY + 10 };
}

function svgRosto(sp, expr, x, y, W = 200) {
  const H = W * 150 / 130;
  return cabeca(sp, x, y, W, H, expr);
}

// ---------- folhas ----------
function folhaFicha(sp) {
  const Wd = 1500, Hd = 1180;
  const corpo = svgJogador(sp, { hy: 205 });
  const exprs = ['EI01', 'EI02', 'EI04', 'EI07', 'EI09', 'EI20'];
  let rostos = '';
  exprs.forEach((ex, i) => {
    const col = i % 3, lin = Math.floor(i / 3);
    const ox = 640 + col * 285, oy = 210 + lin * 420;
    rostos += `<rect x="${ox}" y="${oy - 60}" width="265" height="390" rx="14" fill="#E9E4D6"/>`;
    rostos += `<clipPath id="r${i}"><rect x="${ox}" y="${oy - 60}" width="265" height="390" rx="14"/></clipPath><g clip-path="url(#r${i})">${svgRosto(sp, ex, ox + 52, oy + 62, 160)}</g>`;
    rostos += `<text x="${ox + 132}" y="${oy + 355}" text-anchor="middle" font-family="DejaVu Sans" font-size="22" font-weight="bold" fill="#231819">${ex} · ${NOMES_EXPR[ex]}</text>`;
  });
  const sem = `<text x="40" y="60" font-family="DejaVu Sans" font-size="40" font-weight="bold" fill="#231819">${sp.codigo} · ${sp.nome}</text>
<text x="40" y="98" font-family="DejaVu Sans" font-size="22" fill="#4A4040">${sp.resumo}</text>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${Wd}" height="${Hd}" viewBox="0 0 ${Wd} ${Hd}">
<rect width="${Wd}" height="${Hd}" fill="#F7F3E8"/>${sem}
<rect x="40" y="125" width="560" height="1030" rx="18" fill="#9FD8E6"/>
<g transform="translate(20,0)">${corpo.svg}</g>${rostos}</svg>`;
}
const NOMES_EXPR = { EI01: 'neutro', EI02: 'sorriso', EI04: 'convencido', EI05: 'desdém', EI07: 'grito', EI09: 'susto', EI12: 'dor', EI18: 'dúvida', EI20: 'alegria' };

function folhaElenco(lista) {
  const cols = 5, cw = 330, chh = 600, s = 0.55;
  const lin = Math.ceil(lista.length / cols);
  const Wd = cols * cw, Hd = lin * chh + 40;
  let g = '';
  lista.forEach((sp, i) => {
    const x = (i % cols) * cw, y = 40 + Math.floor(i / cols) * chh;
    const c = svgJogador(sp, { hy: 60 });
    g += `<g transform="translate(${x + cw / 2 - 300 * s},${y}) scale(${s})">${c.svg}</g>`;
    g += `<text x="${x + cw / 2}" y="${y + (c.altura + 40) * s}" text-anchor="middle" font-family="DejaVu Sans" font-size="22" font-weight="bold" fill="#231819">${sp.codigo} ${sp.nome}</text>`;
  });
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${Wd}" height="${Hd}" viewBox="0 0 ${Wd} ${Hd}"><rect width="${Wd}" height="${Hd}" fill="#9FD8E6"/>${g}</svg>`;
}

if (typeof module !== 'undefined') module.exports = { svgJogador, svgRosto, cabeca, folhaFicha, folhaElenco, PELES, EXPR };

// ---------- CLI ----------
if (typeof require !== 'undefined' && require.main === module) {
  (async () => {
    const fs = require('fs'), path = require('path');
    const [json, saida, so] = process.argv.slice(2);
    const dados = JSON.parse(fs.readFileSync(json, 'utf8'));
    for (const j of dados.jogadores) {
      if (typeof j.uniforme === 'string') j.uniforme = Object.assign({}, dados.uniformes[j.uniforme]);
      if (j.chuteiraCor) j.uniforme.chuteira = j.chuteiraCor;
    }
    const lista = dados.jogadores.filter(j => !so || j.codigo === so);
    const { chromium } = require('playwright');
    const b = await chromium.launch();
    const pg = await b.newPage({ deviceScaleFactor: 1 });
    const shot = async (svg, arq) => {
      const w = +svg.match(/width="(\d+)"/)[1], h = +svg.match(/height="(\d+)"/)[1];
      await pg.setViewportSize({ width: w, height: h });
      await pg.setContent(`<html><body style="margin:0">${svg}</body></html>`);
      await pg.screenshot({ path: arq, clip: { x: 0, y: 0, width: w, height: h } });
    };
    fs.mkdirSync(path.join(saida, 'fichas'), { recursive: true });
    fs.mkdirSync(path.join(saida, 'svg'), { recursive: true });
    for (const sp of lista) {
      const nome = `${sp.codigo}_${sp.slug}`;
      const svg = folhaFicha(sp);
      await shot(svg, path.join(saida, 'fichas', nome + '.png'));
      const c = svgJogador(sp, { hy: 60 });
      fs.writeFileSync(path.join(saida, 'svg', nome + '.svg'), `<svg xmlns="http://www.w3.org/2000/svg" width="600" height="${Math.ceil(c.altura)}" viewBox="0 0 600 ${Math.ceil(c.altura)}">${c.svg}</svg>`);
      console.log('ficha', nome);
    }
    if (!so) { await shot(folhaElenco(dados.jogadores), path.join(saida, 'elenco-jogadores.png')); console.log('elenco-jogadores.png'); }
    await b.close();
  })();
}
