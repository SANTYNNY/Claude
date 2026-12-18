// Demo da edição grid2: um exemplo de cada peça (g_*) e o chicote entre cenas.
window.ROTEIRO={base:'../',edicao:'grid2',duracao:44,cenas:[
 {t:0,tipo:'g_tag',rotulo:'O maior erro de quem começa',pre:'Ganhar só com',itens:['Visualizações'],risca:1.2,novo:'muito mais que isso'},
 {t:4,tipo:'g_icones',ent:'chicote',rotulo:'Requisitos do YouTube',itens:[{icone:'inscritos',pilula:'01',nome:'1.000 inscritos',barra:'#4f7cff'},{icone:'relogio',pilula:'02',nome:'4.000 horas',barra:'#e8643c'}],frase:{txt:'pra monetizar',em:1.4}},
 {t:8,tipo:'g_numero',ent:'chicote',rotulo:'Horas assistidas',de:4000,ate:8000,sufixo:' h',sub:'dobrou'},
 {t:11,tipo:'g_anel',ent:'chicote',rotulo:'Taxa de conversão',pct:1,dec:0,sub:'kreatos'},
 {t:14,tipo:'g_caixas',ent:'chicote',rotulo:'Formas de ganhar',itens:[{icone:'olho',txt:'visualizações'},{icone:'loja',txt:'vender produtos'},{icone:'coroa',txt:'seja membro'},{icone:'maos',txt:'parcerias'}],em:[.6,1.3,2,2.7]},
 {t:18,tipo:'g_trilha',ent:'chicote',rotulo:'O caminho',itens:['canal novo','requisitos','monetizou','AdSense','saque']},
 {t:22,tipo:'g_cartao',ent:'chicote',rotulo:'Mínimo para sacar',titulo:'saldo adsense',icone:'dolar',valor:'US$ 100',sub:'por mês'},
 {t:25,tipo:'g_compara',ent:'chicote',rotulo:'Qual plataforma usar',a:{nome:'Kreatos',icone:'troca'},b:{nome:'Remessa Online',icone:'banco'},linhas:[{rot:'Taxa',a:'1%',b:'0,7% a 1,64%',melhor:'a'},{rot:'1º saque',a:'grátis',b:'—',melhor:'a'},{rot:'Tarifa fixa',a:'—',b:'R$ 39,90',melhor:'a'}]},
 {t:30,tipo:'g_linha',ent:'chicote',rotulo:'Quando o YouTube paga',pontos:[{data:'dezembro',txt:'você ganha',icone:'dolar'},{data:'7 a 12 jan',txt:'fechamento',icone:'calendario'},{data:'21 a 26 jan',txt:'pagamento',icone:'banco'}]},
 {t:34,tipo:'g_capas',ent:'chicote',rotulo:'Vídeos do canal',capas:[{img:'capas/futebol/quem-e-yamal.jpg',titulo:'Quem é Yamal?',views:'1,2 mi de views'},{img:'capas/futebol/o-fim-do-city.jpg',titulo:'O fim do City?',views:'840 mil views'},{img:'capas/futebol/briga-feia.jpg',titulo:'A briga feia',views:'510 mil views'}],destaque:0},
 {t:37,tipo:'g_lista',ent:'chicote',titulo:'Shorts',itens:[{txt:'1.000 inscritos'},{txt:'20 milhões de views',extra:'antes 10 mi'}]},
 {t:40,tipo:'g_fim',ent:'chicote'}
],som:{trilhas:[{t:0,nome:'grid2',db:-25}]}};
