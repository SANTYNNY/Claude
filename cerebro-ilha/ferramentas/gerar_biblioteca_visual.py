"""Gera cerebro-ilha/biblioteca-visual.html a partir de indice.json (busca por código ou palavra, abre offline).
Uso: python3 cerebro-ilha/ferramentas/gerar_biblioteca_visual.py"""
import json, os, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(R, "indice.json")))
cards = []
for it in d["itens"]:
    img = f'<img loading="lazy" src="{html.escape(it["imagem"])}">' if it.get("imagem") else '<div class="sem">sem imagem</div>'
    busca = html.escape(" ".join(str(it.get(k) or "") for k in ("codigo", "tipo", "nome", "descricao")).lower())
    cards.append(f'<div class="c" data-t="{busca}">{img}<b>{html.escape(it["codigo"])}</b> <i>{html.escape(it["tipo"] or "")}</i>'
                 f'<p><strong>{html.escape(it["nome"])}</strong><br>{html.escape(it["descricao"])}</p><small>{html.escape(it["documento"])}</small></div>')
page = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Biblioteca visual: estilo Ilha</title>
<style>body{{font-family:system-ui,sans-serif;margin:0;background:#f4f1ea;color:#1b1b1b}}header{{position:sticky;top:0;background:#1b1b1b;color:#fff;padding:12px 16px}}
input{{font-size:16px;padding:8px;width:min(520px,90%);border-radius:6px;border:0}}main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;padding:16px}}
.c{{background:#fff;border-radius:8px;padding:8px;box-shadow:0 1px 3px #0002}}.c img{{width:100%;border-radius:4px}}.sem{{height:60px;display:flex;align-items:center;justify-content:center;color:#999;background:#eee;border-radius:4px}}
p{{font-size:13px;margin:6px 0}}small{{color:#777}}i{{color:#a0522d;font-size:12px}}</style></head><body>
<header><b>Estilo "Ilha": {d['total']} itens</b> · <input id="q" placeholder="busque: PER-I03, gótica, whip, cais, nojo..." autofocus></header>
<main id="m">{''.join(cards)}</main>
<script>q.oninput=()=>{{const v=q.value.toLowerCase();for(const c of m.children)c.style.display=c.dataset.t.includes(v)?'':'none'}}</script></body></html>"""
open(os.path.join(R, "biblioteca-visual.html"), "w").write(page)
print("biblioteca-visual.html:", d["total"], "itens")
