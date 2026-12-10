// Boneco 2D no traço "Ilha" desenhado em vetor, já em peças (rig): cabeça, olhos, sobrancelhas, boca, braços, pernas.
// svgBoneco(spec, pose) → string <g> (figura de 900×1750, virada 3/4 para a direita).
// pose = { cabeca:graus, ombroT, cotoveloT, ombroF, cotoveloF, maoT, maoF, olho, sobr, boca, olhar }
//   olho: 'normal' | 'aberto' | 'fechado' | 'feliz'    sobr: 'neutra' | 'raiva' | 'alta' | 'ironia' | 'triste'
//   boca: 'M' | 'E' | 'A' | 'O' | 'U' | 'S' | 'L' | 'sorriso' | 'grito' | 'torta'
// Regras (cerebro-ilha/2-personagens/02-personagens.md): contorno preto puro uniforme, cor chapada, sem sombra,
// mandíbula grande que avança, olho amendoado com pálpebra reta pesada, nariz comprido de uma linha, boca pequena e baixa.
const OL = '#0A0505', SW = 7, SWI = 4.5;
const p = (d, fill, sw = SW, extra = '') => `<path d="${d}" fill="${fill}" stroke="${OL}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round" ${extra}/>`;
const ln = (d, sw = SWI, cor = OL) => `<path d="${d}" fill="none" stroke="${cor}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"/>`;

function olho(x, y, w, h, tipo, olhar, cores, id) {
  if (tipo === 'fechado') return ln(`M${x - w},${y + 2} Q${x},${y + h * 0.5} ${x + w},${y - 2}`, 6);
  if (tipo === 'feliz') return ln(`M${x - w},${y + 6} Q${x},${y - h * 0.9} ${x + w},${y + 4}`, 6);
  const ab = tipo === 'aberto';
  const top = ab ? y - h * 0.9 : y - 4;
  const scl = ab
    ? `M${x - w},${y} Q${x - w * 0.6},${y - h * 1.2} ${x + w * 0.2},${y - h * 1.1} Q${x + w},${y - h * 0.9} ${x + w},${y} Q${x + w * 0.6},${y + h * 1.1} ${x},${y + h * 1.05} Q${x - w * 0.9},${y + h * 0.8} ${x - w},${y} Z`
    : `M${x - w},${top + 2} L${x + w},${top - 4} Q${x + w * 0.7},${y + h} ${x - w * 0.1},${y + h * 0.95} Q${x - w * 0.9},${y + h * 0.7} ${x - w},${top + 2} Z`;
  const ix = x + w * 0.22 + (olhar || 0) * w * 0.45, iy = ab ? y : y + h * 0.35, ir = ab ? h * 0.42 : h * 0.6;
  let s = `<clipPath id="${id}"><path d="${scl}"/></clipPath>`;
  s += `<path d="${scl}" fill="#FFFFFF"/>`;
  s += `<g clip-path="url(#${id})"><circle cx="${ix}" cy="${iy}" r="${ir}" fill="${cores.iris}" stroke="${OL}" stroke-width="2.5"/><circle cx="${ix + ir * 0.1}" cy="${iy}" r="${ir * 0.45}" fill="${OL}"/></g>`;
  s += `<path d="${scl}" fill="none" stroke="${OL}" stroke-width="3.5" stroke-linejoin="round"/>`;
  if (!ab) s += ln(`M${x - w - 4},${top + 3} L${x + w + 3},${top - 5}`, 8); // pálpebra reta e pesada
  return s;
}

function boca(t, cores) {
  // boca pequena e baixa, perto do queixo (centro ≈ 272,318 no espaço da cabeça)
  const x = 272, y = 318;
  switch (t) {
    case 'M': return ln(`M${x - 24},${y} Q${x},${y + 4} ${x + 22},${y - 3}`, 5);
    case 'E': return p(`M${x - 24},${y - 3} Q${x},${y + 2} ${x + 22},${y - 5} Q${x + 18},${y + 12} ${x},${y + 13} Q${x - 18},${y + 11} ${x - 24},${y - 3} Z`, '#6C0505', 4.5) + p(`M${x - 18},${y - 1} L${x + 17},${y - 3} L${x + 14},${y + 4} L${x - 15},${y + 5} Z`, '#FFFFFF', 3);
    case 'A': return p(`M${x - 26},${y - 6} L${x + 24},${y - 9} Q${x + 22},${y + 28} ${x},${y + 30} Q${x - 22},${y + 28} ${x - 26},${y - 6} Z`, '#6C0505', 4.5) + `<ellipse cx="${x}" cy="${y + 20}" rx="13" ry="7" fill="${'#F27EA2'}"/>` + p(`M${x - 22},${y - 5} L${x + 20},${y - 8} L${x + 18},${y + 1} L${x - 20},${y + 3} Z`, '#FFFFFF', 3);
    case 'O': return p(`M${x},${y - 12} Q${x + 17},${y - 10} ${x + 15},${y + 8} Q${x + 10},${y + 22} ${x - 2},${y + 21} Q${x - 16},${y + 18} ${x - 15},${y + 3} Q${x - 14},${y - 12} ${x},${y - 12} Z`, '#6C0505', 4.5);
    case 'U': return p(`M${x + 2},${y - 7} Q${x + 11},${y - 6} ${x + 10},${y + 4} Q${x + 7},${y + 12} ${x},${y + 11} Q${x - 9},${y + 9} ${x - 8},${y + 1} Q${x - 7},${y - 7} ${x + 2},${y - 7} Z`, '#6C0505', 4.5);
    case 'S': return p(`M${x - 25},${y - 4} L${x + 23},${y - 7} L${x + 21},${y + 8} L${x - 22},${y + 10} Z`, '#FFFFFF', 4.5) + ln(`M${x - 22},${y + 2} L${x + 21},${y}`, 2.5);
    case 'L': return p(`M${x - 24},${y - 5} L${x + 22},${y - 8} Q${x + 20},${y + 20} ${x},${y + 22} Q${x - 20},${y + 20} ${x - 24},${y - 5} Z`, '#6C0505', 4.5) + p(`M${x - 12},${y + 14} Q${x},${y - 4} ${x + 12},${y + 13} Z`, '#F27EA2', 3);
    case 'sorriso': return p(`M${x - 34},${y - 8} Q${x},${y + 6} ${x + 30},${y - 16} Q${x + 22},${y + 22} ${x - 2},${y + 22} Q${x - 26},${y + 18} ${x - 34},${y - 8} Z`, '#FFFFFF', 5) + ln(`M${x - 28},${y + 2} Q${x},${y + 10} ${x + 24},${y - 2}`, 2.5);
    case 'grito': return p(`M${x - 34},${y - 14} L${x + 32},${y - 20} Q${x + 30},${y + 40} ${x},${y + 44} Q${x - 30},${y + 40} ${x - 34},${y - 14} Z`, '#6C0505', 5) + `<ellipse cx="${x}" cy="${y + 32}" rx="18" ry="9" fill="#F27EA2"/>` + p(`M${x - 30},${y - 13} L${x + 28},${y - 18} L${x + 26},${y - 6} L${x - 28},${y - 2} Z`, '#FFFFFF', 3.5);
    case 'torta': return ln(`M${x - 24},${y + 4} Q${x - 4},${y + 2} ${x + 22},${y - 10}`, 5);
  }
  return '';
}

function sobrancelhas(t, cor) {
  const S = {
    neutra: [[160, 134, 200, 128], [228, 128, 284, 122]],
    raiva: [[158, 126, 204, 140], [226, 142, 284, 118]],
    alta: [[160, 120, 200, 110], [228, 110, 284, 104]],
    ironia: [[160, 136, 202, 132], [228, 110, 286, 100]],
    triste: [[160, 124, 202, 134], [226, 134, 284, 116]],
  }[t || 'neutra'];
  return S.map(([a, b, c, d]) => ln(`M${a},${b} L${c},${d}`, 12, cor)).join('');
}

function cabeca(sp, pose, id) {
  const c = sp.cores;
  let s = '';
  // orelha (lado de trás)
  s += p('M112,182 Q78,172 74,206 Q72,246 108,262 Z', c.pele, SW);
  s += ln('M100,198 Q86,206 94,232', 3.5);
  if (sp.brinco) s += `<rect x="86" y="258" width="14" height="14" transform="rotate(45 93 265)" fill="#E9F1F5" stroke="${OL}" stroke-width="3"/>`;
  // crânio + rosto de quinas: testa reta, mandíbula comprida que avança, queixo quadrado
  s += p('M58,64 L250,42 L288,74 L294,152 L290,206 L312,326 L309,366 L186,370 L124,300 Q60,276 46,180 Q40,96 58,64 Z', c.pele);
  // laterais raspadas (2º tom chapado) e barba fina na linha da mandíbula + cavanhaque
  s += `<path d="M60,64 L130,58 L118,150 L120,176 Q84,170 76,200 Q56,176 52,130 Q50,88 60,64 Z" fill="${c.raspado}" stroke="none"/>`;
  s += `<path d="M120,282 L160,312 L214,334 L296,326 L310,316 L312,326 L309,366 L186,370 L124,300 Z" fill="${c.barba}" stroke="none"/>`;
  s += `<path d="M252,294 L298,288 L300,298 L256,304 Z" fill="${c.barba}" stroke="none"/>`;
  // contorno de novo por cima dos 2º tons
  s += p('M58,64 L250,42 L288,74 L294,152 L290,206 L312,326 L309,366 L186,370 L124,300 Q60,276 46,180 Q40,96 58,64 Z', 'none');
  // olhos (o de trás menor), sobrancelhas, nariz comprido de uma linha que sai do contorno
  s += olho(182, 170, 20, 19, pose.olho, pose.olhar, c, id + 'a');
  s += olho(250, 168, 27, 22, pose.olho, pose.olhar, c, id + 'b');
  s += sobrancelhas(pose.sobr, OL);
  s += `<path d="M266,196 L310,252 L270,262 Z" fill="${c.pele}" stroke="none"/>` + ln('M266,196 L310,252 L270,262', 5);
  s += boca(pose.boca || 'M', c);
  // topete descolorido: um bloco só, pontas grandes e afiadas
  s += p('M292,96 L286,42 L262,4 L250,48 L212,-16 L204,44 L164,-12 L158,50 L114,6 L112,58 L64,34 L76,96 L150,92 L240,86 Z', c.cabelo);
  s += ln('M150,84 L128,36 M200,78 L184,22 M246,74 L236,30', 3.5, c.cabeloLinha);
  return s;
}

function braco(x, y, a1, a2, aMao, L1, L2, larg, c, manga, mao) {
  // ombro → cotovelo → pulso, ângulos em graus (0 = para baixo, positivo = para a frente/direita)
  const r = Math.PI / 180;
  const ex = x + Math.sin(a1 * r) * L1, ey = y + Math.cos(a1 * r) * L1;
  const wx = ex + Math.sin((a1 + a2) * r) * L2, wy = ey + Math.cos((a1 + a2) * r) * L2;
  let s = '';
  s += `<path d="M${x},${y} L${ex},${ey} L${wx},${wy}" fill="none" stroke="${OL}" stroke-width="${larg + 2 * SW}" stroke-linecap="round" stroke-linejoin="round"/>`;
  s += `<path d="M${x},${y} L${ex},${ey} L${wx},${wy}" fill="none" stroke="${c.pele}" stroke-width="${larg}" stroke-linecap="round" stroke-linejoin="round"/>`;
  // mão angulosa, dedos retos
  const am = a1 + a2 + (aMao || 0);
  const maos = {
    aberta: 'M-16,-6 L16,-6 L20,30 L12,52 L6,34 L2,56 L-4,36 L-10,54 L-14,34 L-22,44 L-24,22 Z',
    punho: 'M-20,-6 L20,-6 L24,28 L14,40 L-16,40 L-24,26 Z',
    aponta: 'M-18,-6 L18,-6 L22,26 L10,36 L8,86 L-2,86 L-4,38 L-20,34 Z',
  };
  s += `<g transform="translate(${wx},${wy}) rotate(${-am})">${p(maos[mao || 'aberta'], c.pele, SW - 1)}</g>`;
  // manga curta (cobre o começo do braço)
  const mx = x + Math.sin(a1 * r) * 95, my = y + Math.cos(a1 * r) * 95;
  s += `<g transform="translate(${x},${y}) rotate(${-a1})">${p('M-44,-24 L44,-24 L46,96 L-40,100 Z', manga.cor)}${ln('M-40,84 L45,82', 12, manga.punho)}${p('M-44,-24 L44,-24 L46,96 L-40,100 Z', 'none')}</g>`;
  return s;
}

function svgBoneco(sp, pose = {}) {
  const c = sp.cores, u = sp.uniforme;
  const P = Object.assign({ cabeca: 0, ombroT: 8, cotoveloT: -6, ombroF: -10, cotoveloF: 8, olho: 'normal', sobr: 'neutra', boca: 'M', olhar: 0, maoT: 0, maoF: 0 }, pose);
  let s = '';
  // braço de trás (atrás do tronco)
  s += braco(330, 520, P.ombroT, P.cotoveloT, P.maoT, 230, 215, 30, c, { cor: u.camisa, punho: u.gola }, P.maoTtipo);
  // pernas finas e compridas, meião, chuteira grande e chapada virada para a frente
  for (const [hx, hy, kx, ax] of [[450, 960, 440, 436], [548, 962, 552, 560]]) {
    s += `<path d="M${hx},${hy} L${kx},1270 L${ax},1590" fill="none" stroke="${OL}" stroke-width="${34 + 2 * SW}" stroke-linecap="round"/>`;
    s += `<path d="M${hx},${hy} L${kx},1270 L${ax},1590" fill="none" stroke="${c.pele}" stroke-width="34" stroke-linecap="round"/>`;
    s += p(`M${ax - 26},1330 L${ax + 26},1330 L${ax + 25},1600 L${ax - 25},1600 Z`, u.meiao);
    s += ln(`M${ax - 24},1362 L${ax + 24},1362`, 9, u.meiaoFaixa) + ln(`M${ax - 24},1380 L${ax + 24},1380`, 9, u.gola);
    s += p(`M${ax - 32},1590 L${ax + 24},1586 Q${ax + 110},1600 ${ax + 118},1648 L${ax - 38},1652 Z`, u.chuteira);
    s += ln(`M${ax - 20},1652 L${ax - 20},1664 M${ax + 30},1652 L${ax + 30},1664 M${ax + 80},1652 L${ax + 80},1664`, 8);
  }
  // calção
  s += p('M408,790 L580,790 L600,968 L502,972 L494,900 L486,972 L388,966 Z', u.calcao);
  // pescoço fino e comprido (bem mais estreito que a mandíbula)
  s += p('M462,360 L512,362 L514,500 L460,500 Z', c.pele);
  // tronco em trapézio: ombro largo, cintura fina
  s += p('M318,488 Q330,466 372,462 L462,456 L514,458 L612,470 Q652,480 650,512 L576,800 L414,800 Z', u.camisa);
  s += p('M454,456 L488,520 L522,458 L536,462 L488,548 L440,460 Z', u.gola, SW - 1);
  s += `<text x="${sp.numeroX || 520}" y="690" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="110" fill="${u.numero}" stroke="${OL}" stroke-width="6" paint-order="stroke" stroke-linejoin="round" transform="skewY(2)">${sp.numero}</text>`;
  // braço da frente
  s += braco(632, 526, P.ombroF, P.cotoveloF, P.maoF, 230, 215, 30, c, { cor: u.camisa, punho: u.gola }, P.maoFtipo);
  // cabeça (gira no pescoço)
  s += `<g transform="translate(300,40) rotate(${P.cabeca} 190 360)">${cabeca(sp, P, 'h' + Math.random().toString(36).slice(2, 7))}</g>`;
  return s;
}

const NEYMAR_ILHA = {
  nome: 'Neymar (traço Ilha, vetor)', numero: 10, brinco: true,
  cores: { pele: '#D49464', raspado: '#6A4C34', barba: '#4A3426', cabelo: '#E8C770', cabeloLinha: '#B8903E', iris: '#7A4A22' },
  uniforme: { camisa: '#F2CF2B', gola: '#1E8A43', numero: '#1E8A43', calcao: '#2A4BA8', meiao: '#FFFFFF', meiaoFaixa: '#F2CF2B', chuteira: '#F25CA2' },
};

if (typeof module !== 'undefined') module.exports = { svgBoneco, cabeca, NEYMAR_ILHA };
