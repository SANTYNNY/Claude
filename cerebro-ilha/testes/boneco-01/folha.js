const {svgBoneco,cabeca,NEYMAR_ILHA:N}=require('/home/user/Claude/cerebro-ilha/ferramentas/boneco_ilha.js');
const fs=require('fs');
const exprs=[['neutro',{}],['sorriso',{boca:'sorriso',sobr:'ironia'}],['convencido',{boca:'torta',sobr:'ironia',olhar:0.5}],['grito',{olho:'normal',sobr:'raiva',boca:'grito'}],['susto',{olho:'aberto',sobr:'alta',boca:'O'}],['alegria',{olho:'feliz',sobr:'alta',boca:'A'}],['dor',{olho:'fechado',sobr:'triste',boca:'grito'}],['fala A',{boca:'A'}],['fala E',{boca:'E'}],['fala O',{boca:'O'}],['fala S',{boca:'S'}],['fala L',{boca:'L'}]];
let g=`<rect width="2400" height="1800" fill="#F7F3E8"/><rect x="20" y="20" width="900" height="1760" rx="20" fill="#B7C9A0"/>`;
g+=`<g transform="translate(20,60)">${svgBoneco(N,{boca:'sorriso',sobr:'ironia',ombroF:-14,cotoveloF:10,ombroT:10,cotoveloT:-8})}</g>`;
exprs.forEach(([n,e],i)=>{const x=960+(i%4)*355,y=40+Math.floor(i/4)*580;
 g+=`<rect x="${x}" y="${y}" width="335" height="540" rx="16" fill="#C9D6E2"/><g transform="translate(${x-20},${y+80}) scale(1.05)">${cabeca(N,Object.assign({olho:'normal',sobr:'neutra',boca:'M'},e),'e'+i)}</g><text x="${x+167}" y="${y+520}" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="28" fill="#231819">${n}</text>`});
fs.writeFileSync('folha.svg',`<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="1800">${g}</svg>`);
