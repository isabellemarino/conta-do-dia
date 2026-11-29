"""Gera as páginas de matéria (artigos/*.html) e liga as notícias do index.html a elas.

Uso: python3 build.py   (gera PT em artigos/ e EN em en/artigos/)
"""
import html, os, re
from artigos import ARTIGOS, EDICAO

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..900;1,9..144,400..900&family=Bricolage+Grotesque:opsz,wght@12..96,600..800'
         '&family=DM+Sans:ital,opsz,wght@0,9..40,400..700;1,9..40,400&family=DM+Mono:wght@400;500&display=swap">')

def esc(t):
    return html.escape(t, quote=False)

TXT = {
 "pt": dict(lang="pt-BR", voltar="← Voltar ao jornal", por="Por The Queen's News · com base em", orig="Fonte original",
            ler="Ler em", outras="Outras matérias", rodape="Resumo em português feito pelo Claude a partir da fonte."),
 "en": dict(lang="en", voltar="← Back to the paper", por="By The Queen's News · based on", orig="Original source",
            ler="Read on", outras="More stories", rodape="Summary in English written by Claude from the source."),
}

def lang_switch(lang, slug):
    """Botão PT | EN. Em PT os artigos ficam em artigos/, em EN em en/artigos/."""
    if lang == "pt":
        return f'<span class="lang"><b>PT</b> | <a href="../en/artigos/{slug}.html" hreflang="en">EN</a></span>'
    return f'<span class="lang"><a href="../../artigos/{slug}.html" hreflang="pt">PT</a> | <b>EN</b></span>'

def artigo_html(a, ant, prox, lang="pt"):
    t = TXT[lang]
    css = "../style.css" if lang == "pt" else "../../style.css"
    corpo = "\n".join(f"      <p>{esc(p)}</p>" for p in a["corpo"])
    cit = ""
    if a.get("citacao"):
        q, quem = a["citacao"]
        aspas = ("“", "”")
        cit = f'\n    <blockquote class="pull"><p>{aspas[0]}{esc(q)}{aspas[1]}</p><cite>{esc(quem)}</cite></blockquote>'
    nav = f'<nav class="pager artnav" aria-label="{t["outras"]}">'
    nav += f'<a class="btn" href="{ant["slug"]}.html">← {esc(ant["titulo"])}</a>' if ant else '<span></span>'
    nav += f'<a class="btn" href="{prox["slug"]}.html">{esc(prox["titulo"])} →</a>' if prox else '<span></span>'
    nav += '</nav>'
    return f"""<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(a["titulo"])} · The Queen's News</title>
<meta name="qn-edicao" content="{EDICAO}">
{FONTS}
<link rel="stylesheet" href="{css}">
</head>
<body>
<div class="sheet">
  <div class="topline"><a href="../index.html#{a["pagina"]}">{t["voltar"]}</a><span>{esc(a["secao"])}</span>{lang_switch(lang, a["slug"])}</div>
  <header class="mast small"><a href="../index.html"><h1>The Queen's News</h1></a></header>
  <article class="materia" data-slug="{a["slug"]}">
    <span class="kicker red">{esc(a["secao"])}</span>
    <h2>{esc(a["titulo"])}</h2>
    <p class="deck">{esc(a["linha_fina"])}</p>
    <p class="byline">{t["por"]} {esc(a["fonte"])} · {esc(a["data"])}</p>{cit}
    <div class="texto">
{corpo}
    </div>
    <aside class="fonte box"><span class="kicker">{t["orig"]}</span>
      <p><a href="{a["url"]}" target="_blank" rel="noopener">{t["ler"]} {esc(a["fonte"])} ↗</a></p></aside>
  </article>
  {nav}
  <footer><a href="../index.html#{a["pagina"]}">{t["voltar"]}</a><span>{t["rodape"]}</span></footer>
</div>
<script src="{css.replace('style.css', 'votos.js')}"></script>
<script src="{css.replace('style.css', 'chat.js')}"></script>
</body>
</html>
"""

def artigos_em(lang):
    if lang == "pt":
        return ARTIGOS
    from artigos_en import EN
    return [{**a, **EN[a["slug"]]} for a in ARTIGOS]

def gerar_artigos():
    """Gera artigos/*.html (PT) e en/artigos/*.html (EN)."""
    for lang, pasta in (("pt", "artigos"), ("en", "en/artigos")):
        os.makedirs(pasta, exist_ok=True)
        lista = artigos_em(lang)
        for i, a in enumerate(lista):
            ant = lista[i-1] if i > 0 else None
            prox = lista[i+1] if i < len(lista)-1 else None
            with open(f"{pasta}/{a['slug']}.html", "w", encoding="utf-8") as f:
                f.write(artigo_html(a, ant, prox, lang))

def main():
    gerar_artigos()
    if "artigos/" in open("index.html", encoding="utf-8").read():
        print("index.html já tem os links; só as matérias foram geradas")
        return

    s = open("index.html", encoding="utf-8").read()
    head, rest = s.split('<main id="jornal">', 1)
    main_html, tail = rest.split("</main>", 1)
    it = iter(ARTIGOS)
    def troca(m):
        a = next(it)
        href, texto = m.group(1), m.group(2)
        if m.group(0).startswith('<a href') and texto in ("The Rio Times", "Carbon Brief", "Financial Times", "SciTechDaily", "IT Brief"):
            return f'<a class="ler" href="artigos/{a["slug"]}.html">Ler a matéria →</a> · {texto}</a>'[:-4]
        return f'<a href="artigos/{a["slug"]}.html">{texto}</a>'
    main_html = re.sub(r'<a href="(https?://[^"]+|artigos/[^"]+)">([^<]*)</a>', troca, main_html)
    left = list(it)
    assert not left, f"sobraram {len(left)} matérias sem link"
    open("index.html", "w", encoding="utf-8").write(head + '<main id="jornal">' + main_html + "</main>" + tail)
    print(f"{len(ARTIGOS)} matérias geradas")

if __name__ == "__main__":
    main()
