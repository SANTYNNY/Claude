# Lê as tabelas markdown dos documentos e gera biblioteca.json (códigos -> campos).
import re,json,os,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def tabelas(path):
    out=[]; head=None
    for line in open(path,encoding="utf-8"):
        if not line.startswith("|"): head=None; continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if set("".join(cells))<=set("-: "): continue
        if head is None: head=cells; continue
        out.append(dict(zip(head,cells)))
    return out
lib={"estilo":"sitcom 2D de futebol (reality show na mansão)","referencias":"5-referencias/","itens":{}}
for p in sorted(glob.glob(f"{R}/*/*.md")):
    rel=os.path.relpath(p,R)
    for row in tabelas(p):
        k=next(iter(row.values()),"")
        m=re.match(r"`?([A-Z]{2,4}(?:-[A-Z0-9]+|\d{2})(?:-[A-Z]+)?)`?",k)
        if m and m.group(1)!="PAL-" : lib["itens"].setdefault(m.group(1),dict(doc=rel,**{a:re.sub(r"\*\*|`","",b) for a,b in row.items()}))
lib["tokens"]={"TR-CONTORNO":"#231608","ES-BRANCO":"#F8F6EF","BO-INTERIOR":"#5A1F1F","BO-LINGUA":"#E58A8A",
 "PE-CLARA":["#F4D8C8","#D0B292"],"PE-MEDIA":["#DDA281","#B88365"],"PE-MORENA":["#B18E73","#765D4C"],"PE-ESCURA":["#593D3C","#3A2626"],
 "CAB-GRISALHO":"#C9C8C8","DOURADO-PLACA":["#E8C27A","#8C6A2E","#2A1A0E"],"CHROMA":"#00FF00"}
lib["animacao"]={"qps":24,"passo_desenho_quadros":2,"desenhos_por_s_dialogo":[6,12.5],"piscada_intervalo_s":[2,5],"piscada_quadros":[2,4],"camera_parada_frac":0.7,"plano_medio_s":[2.5,3.0],"chicote_quadros":5}
lib["formato"]={"largura":1920,"altura":1080,"duracao_episodio_s":[190,405]}
json.dump(lib,open(f"{R}/biblioteca.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(lib["itens"]),"itens")
