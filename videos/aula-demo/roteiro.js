// Demo do estilo "aula motion" — testa todos os tipos de cena com exemplos dos projetos do usuário.
window.ROTEIRO={
 base:'../',  // caminhos de imagem relativos a cerebro-aula/
 duracao:36,
 cenas:[
  {t:0,   tipo:'cartoes', modo:'leque', imgs:['projetos/quadros/urso-soldado_2.jpg','projetos/quadros/taxis-do-marne_2.jpg','projetos/quadros/urso-soldado_4.jpg','projetos/quadros/taxis-do-marne_4.jpg','projetos/quadros/urso-soldado_5.jpg'], cw:300},
  {t:3.0, tipo:'chat', ent:'subir', texto:'Crie um vídeo de 60 s no estilo cartoon 2D em cenário 3D.', anexos:['projetos/quadros/urso-soldado_1.jpg','projetos/quadros/taxis-do-marne_1.jpg'], enviar:true},
  {t:6.6, tipo:'palavra', ent:'orbe', texto:'PROBLEMA', y:380},
  {t:8.4, tipo:'titulo', ent:'zoom', rotulo:'Passo 02', titulo:'Biblioteca', img:'projetos/quadros/urso-soldado_3.jpg', sub:'cerebro/ · 178 itens'},
  {t:11.4,tipo:'numeros', ent:'subir', itens:[{rotulo:'Quadro',de:0,ate:60},{rotulo:'Tempo',de:0,ate:2.5,dec:2,suf:' s'},{rotulo:'Escala',de:1,ate:2.23,dec:2,suf:'×'}]},
  {t:14.4,tipo:'numero', ent:'lado', icone:'cerebro', rotulo:'Estimativa', valor:'10×', troca:[{em:1.6,valor:'15×'}], acima:'até', abaixo:'mais rápido'},
  {t:17.4,tipo:'icones', ent:'zoom', itens:[{icone:'arquivo',rotulo:'Roteiro'},{icone:'usuario',rotulo:'Elenco'},{icone:'grafico',rotulo:'Curvas V01–V17'}], setas:true},
  {t:20.4,tipo:'janela', ent:'subir', titulo:'.claude/skills/video-cartoon-2d-3d/SKILL.md', fonte:28, linhas:['<span class="c">---</span>','<span class="k">name:</span> <span class="s">video-cartoon-2d-3d</span>','<span class="k">description:</span> Cria um vídeo curto (≈60 s, 9:16)','<span class="c">---</span>','<span class="f"># Três regras acima de tudo</span>','1. A biblioteca manda.','2. A referência são os vídeos ORIGINAIS.','3. Estilo inegociável.'], cps:80},
  {t:24.0,tipo:'compara', ent:'feixe', a:{img:'projetos/quadros/taxis-do-marne_3.jpg',rotulo:'Antes',tag:'24,0 s'}, b:{img:'projetos/quadros/urso-soldado_3.jpg',rotulo:'Depois',tag:'19,5 s'}, meio:'40', meioSub:'quadros'},
  {t:27.2,tipo:'lista', ent:'subir', titulo:'Proponha dez histórias com gancho, tensão e revelação.', itens:['Os táxis do Marne','O urso que virou soldado','O exército fantasma','O cavalo no telhado','A baleia perdida','O farol de meio-dia','O carteiro das pegadas','A orquestra da piscina','O cão do último ônibus','A ilha no metrô']},
  {t:30.4,tipo:'pasta', ent:'zoom', rotulo:'video-cartoon-2d-3d', arquivos:['SKILL.md','roteiro.md','curvas.js']},
  {t:33.0,tipo:'logo', ent:'feixe', icone:'claude', nome:'Claude', sub:'Opus 5.5 · Claude Code'}
 ],
 som:{trilhas:[{t:0,nome:'animada'},{t:7.4,nome:'tensao'},{t:11.4,nome:'neutra'},{t:24,nome:'animada'}], cortes:[{t:6.5,dur:.9}], sfx:[{t:5.0,nome:'riser',db:-16},{t:11.6,nome:'contador',db:-20},{t:30.9,nome:'pop',db:-16}]},
 cursor:[{t:5.1,x:1400,y:760,esconde:true},{t:5.2,x:1400,y:760},{t:5.75,x:1500,y:660,clique:true,dur:.5},{t:6.5,x:1500,y:660,esconde:true}]
};
