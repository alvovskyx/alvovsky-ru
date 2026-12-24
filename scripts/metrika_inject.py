"""Insert (or replace) the Yandex Metrika snippet before </head> on every public page.

Usage: python3 scripts/metrika_inject.py snippet.html
Idempotent: the block between the markers is replaced on rerun.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- metrika:start -->", "<!-- metrika:end -->"
SKIP = {"probe"}

snippet = pathlib.Path(sys.argv[1]).read_text().strip()
block = f"{START}\n{snippet}\n{END}\n"
pages = [p for p in ROOT.glob("**/index.html") if p.parent.name not in SKIP and "node_modules" not in p.parts]
pages += list((ROOT / "src").glob("*.html"))  # sources of generated pages

for p in pages:
    html = p.read_text()
    block = f"{START}\n{snippet}\n{END}\n"
    if p.parent.name == "tokencheck":  # shows numbers from the visitor's own logs: no session recording
        block = block.replace("webvisor:true, clickmap:true", "webvisor:false, clickmap:false")
    if START in html:
        html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", block, html, flags=re.S)
    else:
        html = html.replace("</head>", block + "</head>", 1)
    p.write_text(html)
    print("ok", p.relative_to(ROOT), html.count(START))
