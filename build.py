"""Gera as páginas de matéria (artigos/*.html) e liga as notícias do index.html a elas.

Uso: python3 build.py
"""
import html, os, re
from artigos import ARTIGOS

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..900;1,9..144,400..900&family=Bricolage+Grotesque:opsz,wght@12..96,600..800'
         '&family=DM+Sans:ital,opsz,wght@0,9..40,400..700;1,9..40,400&family=DM+Mono:wght@400;500&display=swap">')

def esc(t):
    return html.escape(t, quote=False)

def artigo_html(a, ant, prox):
    corpo = "\n".join(f"      <p>{esc(p)}</p>" for p in a["corpo"])
    cit = ""
    if a.get("citacao"):
        t, quem = a["citacao"]
        cit = f'\n    <blockquote class="pull"><p>“{esc(t)}”</p><cite>{esc(quem)}</cite></blockquote>'
    nav = '<nav class="pager artnav" aria-label="Outras matérias">'
    nav += f'<a class="btn" href="{ant["slug"]}.html">← {esc(ant["titulo"])}</a>' if ant else '<span></span>'
    nav += f'<a class="btn" href="{prox["slug"]}.html">{esc(prox["titulo"])} →</a>' if prox else '<span></span>'
    nav += '</nav>'
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(a["titulo"])} · The Queen's News</title>
{FONTS}
<link rel="stylesheet" href="../style.css">
</head>
<body>
<div class="sheet">
  <div class="topline"><a href="../index.html#{a["pagina"]}">← Voltar ao jornal</a><span>{esc(a["secao"])}</span><span>The Queen's News</span></div>
  <header class="mast small"><a href="../index.html"><h1>The Queen's News</h1></a></header>
  <article class="materia">
    <span class="kicker red">{esc(a["secao"])}</span>
    <h2>{esc(a["titulo"])}</h2>
    <p class="deck">{esc(a["linha_fina"])}</p>
    <p class="byline">Por The Queen's News · com base em {esc(a["fonte"])} · {esc(a["data"])}</p>{cit}
    <div class="texto">
{corpo}
    </div>
    <aside class="fonte box"><span class="kicker">Fonte original</span>
      <p><a href="{a["url"]}" target="_blank" rel="noopener">Ler em {esc(a["fonte"])} ↗</a></p></aside>
  </article>
  {nav}
  <footer><a href="../index.html#{a["pagina"]}">← Voltar ao jornal</a><span>Resumo em português feito pelo Claude a partir da fonte.</span></footer>
</div>
</body>
</html>
"""

def main():
    os.makedirs("artigos", exist_ok=True)
    for i, a in enumerate(ARTIGOS):
        ant = ARTIGOS[i-1] if i > 0 else None
        prox = ARTIGOS[i+1] if i < len(ARTIGOS)-1 else None
        with open(f"artigos/{a['slug']}.html", "w", encoding="utf-8") as f:
            f.write(artigo_html(a, ant, prox))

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
