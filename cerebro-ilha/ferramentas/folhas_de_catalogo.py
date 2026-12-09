"""Gera as folhas de expressões, cenários, objetos e FX a partir dos tempos (s) listados.
Uso: python3 -I folhas_de_catalogo.py <video.mp4> <pasta_saida>"""
import cv2, numpy as np, os, json, sys
cap=cv2.VideoCapture(sys.argv[1]); fps=cap.get(5)
def grab(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES,int(round(t*fps))); ok,f=cap.read(); return f
def sheet(items,path,cols=4,w=400):
    h=int(w*9/16); ims=[]
    os.makedirs(os.path.dirname(path)+'/individuais',exist_ok=True)
    for code,name,t in items:
        f=grab(t); cv2.imwrite(os.path.dirname(path)+f'/individuais/{code}.jpg',cv2.resize(f,(640,360)),[cv2.IMWRITE_JPEG_QUALITY,85])
        im=cv2.resize(f,(w,h)); cv2.rectangle(im,(0,0),(w,22),(0,0,0),-1)
        cv2.putText(im,f"{code} {name} ({t:.1f}s)",(4,16),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,255,255),1); ims.append(im)
    while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(path,np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[cv2.IMWRITE_JPEG_QUALITY,82])
EXP=[("EI01","neutro-falando",165.0),("EI02","sorriso-largo-dentes",225.0),("EI03","riso-boca-D",296.6),("EI04","convencido-sorriso-de-lado",324.0),
("EI05","desdem-olhos-semicerrados",531.8),("EI06","nojo-careta",299.4),("EI07","raiva-grito",543.4),("EI08","constrangido-dentes-cerrados",644.0),
("EI09","susto-olhos-arregalados",1204.4),("EI10","flerte-olhar-de-lado",1146.4),("EI11","entediado-sonolento",445.2),("EI12","grito-de-medo",1060.9),
("EI13","desmaio-suspiro",694.5),("EI14","choro-drama",953.0),("EI15","esforco",623.0),("EI16","fofura-maos-no-peito",560.0),
("EI17","ameaca-punho",314.6),("EI18","duvida-boca-torta",850.8),("EI19","olhar-de-lado-desconfiado",742.8),("EI20","alegria-boba",657.5)]
CEN=[("CEN-I01","cais-e-placa",250.0),("CEN-I02","ilha-vista-geral",1263.8),("CEN-I03","clareira-da-fogueira",53.0),("CEN-I04","floresta-azul",58.0),
("CEN-I05","lago-e-morros-roxos",339.5),("CEN-I06","praia",133.0),("CEN-I07","cachoeira",118.5),("CEN-I08","confessionario-banheiro",982.0),
("CEN-I09","chales-exterior",1018.0),("CEN-I10","chale-interior",1023.0),("CEN-I11","varanda-do-chale",1045.0),("CEN-I12","banheiros-comunitarios",1051.5),
("CEN-I13","refeitorio-exterior",1153.5),("CEN-I14","refeitorio-interior",1158.0),("CEN-I15","balcao-da-cozinha",1168.4),("CEN-I16","penhasco-barbatana",1258.5),
("CEN-I17","topo-do-penhasco",1255.6),("CEN-I18","iate-no-lago",428.8),("CEN-I19","ceu-com-sol-espiral",346.0),("CEN-I20","noite-fogueira-lua",149.0),
("CEN-I21","clareira-entardecer",812.0),("CEN-I22","cais-visto-do-alto",822.0),("CEN-I23","sob-o-cais",165.0),("CEN-I24","refeitorio-mesas",1231.0)]
OBJ=[("OBJ-I01","iate-branco",549.2),("OBJ-I02","pilha-de-malas",347.0),("OBJ-I03","bandeira-do-time",906.5),("OBJ-I04","camera-no-totem",85.0),
("OBJ-I05","claquete",99.0),("OBJ-I06","refletor",96.0),("OBJ-I07","bandeja-de-comida",1218.0),("OBJ-I08","machado-cravado",1135.0),
("OBJ-I09","barata",1130.2),("OBJ-I10","cervo",871.6),("OBJ-I11","tubarao",1286.4),("OBJ-I12","urso",74.5),
("OBJ-I13","larva-no-prato",76.0),("OBJ-I14","mergulhao-no-vaso",999.0),("OBJ-I15","gaivota-presa",447.0),("OBJ-I16","foto-revelada",795.5),
("OBJ-I17","alto-falante",302.6),("OBJ-I18","prancha-de-surfe",460.0),("OBJ-I19","bau-de-tesouro",66.0),("OBJ-I20","marshmallow",56.0)]
FX=[("FX-I01","splash-gigante",343.6),("FX-I02","borrao-whip-pan",556.22),("FX-I03","borrao-iate-wipe",171.8),("FX-I04","estatica-de-tv",975.6),
("FX-I05","flash-branco",71.95),("FX-I06","dissolve",67.6),("FX-I07","aro-de-fogo",145.4),("FX-I08","smear-prancha",459.5),
("FX-I09","gotas-cabelo-molhado",415.0),("FX-I10","tela-vermelha-escura",1131.0),("FX-I11","molho-espirrando",1226.0),("FX-I12","fade-para-preto",801.5),
("FX-I13","letterbox",96.9),("FX-I14","poca-dagua",353.5),("FX-I15","salto-com-smear",729.75),("FX-I16","cortina-bandeira",909.0)]
base=sys.argv[2]
sheet(EXP,f'{base}/expressoes/folha-expressoes.jpg')
sheet(CEN,f'{base}/cenarios/folha-cenarios.jpg')
sheet(OBJ,f'{base}/objetos/folha-objetos.jpg')
sheet(FX,f'{base}/fx/folha-fx.jpg')
json.dump(dict(EXP=EXP,CEN=CEN,OBJ=OBJ,FX=FX),open(f'{base}/itens.json','w'),ensure_ascii=False)
