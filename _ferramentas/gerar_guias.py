"""
Gera a pasta guias/ (índice + uma página por guia) e a seção de guias da página inicial.
Uso: python3 _ferramentas/gerar_guias.py   (rodar na raiz do site)
"""

import html
import re
from pathlib import Path

from guias import GUIAS, TAG_AMAZON

RAIZ = Path(__file__).resolve().parent.parent
DATA = "02/12/2026"
AVISO = "Como Associado da Amazon, eu ganho com compras qualificadas."


def link(asin):
    return f"https://www.amazon.com.br/dp/{asin}?tag={TAG_AMAZON}"


def pagina(titulo, descricao, conteudo, raiz="../"):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)} · Ego Promoções</title>
<meta name="description" content="{html.escape(descricao)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{raiz}estilo.css">
</head>
<body>
<header class="topbar">
  <div class="wrap">
    <a class="brand" href="{raiz}index.html">
      <img src="{raiz}logo.png" alt="Logo Ego">
      <div><strong>Ego Promoções</strong><small>Ofertas reais e guias de compra</small></div>
    </a>
    <nav class="nav"><a href="{raiz}guias/index.html">Guias</a><a href="{raiz}index.html#sobre">Sobre</a></nav>
  </div>
</header>
<main class="artigo">
  <div class="wrap estreito">
{conteudo}
  </div>
</main>
<footer>
  <div class="wrap">
    <img src="{raiz}logo.png" alt="">
    <span><b>{AVISO}</b> Ego Promoções é um projeto independente de indicação de produtos e ofertas. Os links levam para a página do produto na loja; os preços e a disponibilidade são os mostrados lá no momento da compra.</span>
  </div>
</footer>
</body>
</html>
"""


def guia_html(g, anterior, proximo):
    nav = []
    if anterior:
        nav.append(f'<a href="{anterior["slug"]}.html">← {html.escape(anterior["titulo"])}</a>')
    if proximo:
        nav.append(f'<a href="{proximo["slug"]}.html">{html.escape(proximo["titulo"])} →</a>')
    conteudo = f"""    <p class="migalha"><a href="index.html">Guias</a> · {html.escape(g["tema"])}</p>
    <h1>{html.escape(g["titulo"])}</h1>
    <p class="meta">Publicado em {DATA} · Ego Promoções</p>
    <p class="linha-fina">{html.escape(g["resumo"])}</p>
    <aside class="produto">
      <div><span class="tag">Produto indicado</span><b>{html.escape(g["produto"])}</b></div>
      <a class="botao" href="{link(g["asin"])}" target="_blank" rel="sponsored nofollow noopener">Ver preço na Amazon</a>
    </aside>
{g["corpo"].strip()}
    <aside class="produto">
      <div><span class="tag">Gostou?</span><b>{html.escape(g["produto"])}</b></div>
      <a class="botao" href="{link(g["asin"])}" target="_blank" rel="sponsored nofollow noopener">Ver preço na Amazon</a>
    </aside>
    <p class="divulgacao">{AVISO} O preço e a disponibilidade podem mudar; confira na página do produto.</p>
    <nav class="vizinhos">{"".join(nav)}</nav>"""
    return pagina(g["titulo"], g["resumo"], conteudo)


def cartoes(raiz=""):
    itens = []
    for g in GUIAS:
        itens.append(
            f'<a class="cartao" href="{raiz}{g["slug"]}.html"><span class="tag">{html.escape(g["tema"])}</span>'
            f'<b>{html.escape(g["titulo"])}</b><span>{html.escape(g["resumo"])}</span></a>'
        )
    return "\n      ".join(itens)


def main():
    pasta = RAIZ / "guias"
    pasta.mkdir(exist_ok=True)
    for i, g in enumerate(GUIAS):
        anterior = GUIAS[i - 1] if i else None
        proximo = GUIAS[i + 1] if i + 1 < len(GUIAS) else None
        (pasta / f"{g['slug']}.html").write_text(guia_html(g, anterior, proximo), encoding="utf-8")
    indice = f"""    <h1>Guias e indicações</h1>
    <p class="linha-fina">Produtos que aparecem nos nossos grupos de ofertas, explicados: para quem servem, o que têm de bom e o que considerar antes de comprar.</p>
    <div class="cartoes">
      {cartoes()}
    </div>
    <p class="divulgacao">{AVISO}</p>"""
    (pasta / "index.html").write_text(
        pagina("Guias e indicações", "Guias de compra e indicações de produtos do Ego Promoções.", indice), encoding="utf-8"
    )

    # Página inicial: bloco entre os marcadores <!-- guias --> e <!-- /guias -->.
    inicio = RAIZ / "index.html"
    texto = inicio.read_text(encoding="utf-8")
    bloco = f"""<!-- guias -->
    <section class="section" id="guias">
      <div class="label">
        <div class="tag">Guias</div>
        <h2>Guias e indicações</h2>
        <p>Produtos que aparecem nos grupos, explicados com calma. <a href="guias/index.html">Ver todos</a></p>
      </div>
      <div class="cartoes">
      {cartoes("guias/")}
      </div>
    </section>
    <!-- /guias -->"""
    texto = re.sub(r"<!-- guias -->.*?<!-- /guias -->", lambda _: bloco, texto, flags=re.S)
    inicio.write_text(texto, encoding="utf-8")
    print(f"{len(GUIAS)} guias gerados com a tag {TAG_AMAZON}")


if __name__ == "__main__":
    main()
