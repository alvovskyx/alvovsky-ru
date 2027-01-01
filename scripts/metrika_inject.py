"""Put the cookie consent script before </head> and the legal links into the footer of every public page.

Usage: python3 scripts/metrika_inject.py, then build_ru.py. Idempotent: blocks between markers are replaced.
Yandex Metrica itself is loaded by assets/consent.js, only after the visitor agrees.
"""
import pathlib, re
from seo import seo

ROOT = pathlib.Path(__file__).resolve().parent.parent
NO_COUNTER = {"probe"}            # promises to store nothing
NO_RECORDING = {"tokencheck"}     # shows numbers from the visitor's own logs

def put(html, name, body, before):
    a, b = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    html = re.sub(re.escape(a) + r".*?" + re.escape(b) + r"\n?", "", html, flags=re.S)
    return html.replace(before, f"{a}{body}{b}\n{before}", 1) if body else html

for p in sorted([*ROOT.glob("**/index.html"), *(ROOT / "src").glob("*.html")]):
    if "node_modules" in p.parts: continue
    html, name = p.read_text(), p.parent.name
    if p.parent.parent.name == "ru" and (ROOT / name / "index.html").exists(): continue  # baked by build_ru.py
    ru = re.search(r'<html[^>]*lang="ru"', html) is not None
    def link(attrs, en, rus): return f'<a {attrs}>{rus}</a>' if ru else f'<a {attrs} data-ru="{rus}">{en}</a>'
    counter = name not in NO_COUNTER
    html = put(html, "metrika", counter and f'<script defer src="/assets/consent.js?v=2"{" data-nowv" if name in NO_RECORDING else ""}></script>', "</head>")
    html = put(html, "legal", link('href="/oferta/"', "Terms and refunds", "Оферта и возврат") + link('href="/privacy/"', "Privacy", "Обработка данных") + (link('href="/consent/" data-consent', "Cookies", "Cookie") if counter else ""), "</footer>" if "</footer>" in html else "</section></main>")
    html = seo(html, name)
    p.write_text(html)
    print("ok", p.relative_to(ROOT), "counter" if counter else "no counter", "footer" if "legal:start" in html else "NO FOOTER")
