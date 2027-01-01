"""Render static Russian product pages: ru/<page>/index.html from <page>/index.html.

The pages keep both languages in one file (English markup + RU dictionary applied by JS), so crawlers
saw English text with an English canonical on /ru/*. This bakes the dictionary into the markup.
Usage: python3 scripts/build_ru.py [--check]   (rerun after editing any source page)
--check: exit 1 if a generated page is out of date.
"""
import pathlib, re, sys
from seo import seo
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DESC = {
    "tokenfixer": "PDF-гайд и архив с готовыми настройками, хуками и скиллами, чтобы тратить меньше токенов в Claude Code. 7 000 ₽, один платёж. Оплата картой или СБП.",
    "jobfixer": "Конвейер поиска работы для Claude Code: поиск на hh.ru, отсев, разбор вакансии, сопроводительное письмо со слепым рецензентом и проверкой фактов. 7 000 ₽, один платёж.",
    "mediafixer": "Свой Telegram-бот: отправляете ссылку из YouTube, Instagram, X, TikTok и ещё 1 800 сайтов, получаете файл, расшифровку, краткое содержание и русскую озвучку. 7 000 ₽, один платёж.",
    "ytfixer": "Конвейер YouTube-канала: сценарий, голос, музыка, монтаж и загрузка по расписанию. Каждый ролик вы одобряете в Telegram, без вашего «да» ничего не выходит. 7 000 ₽.",
    "analystfixer": "Пять готовых сценариев для Claude Code, OpenCode или Codex: сверка, свод, чистка выгрузок, аудит финмодели, план-факт. Считают скрипты на Python, а не модель. 690 ₽, один платёж.",
    "probe": "IP по обе стороны границы, утечки DNS и WebRTC, 30 сервисов, заморозка TCP после 16-20 КБ. Работает в вашем браузере, ничего не сохраняет.",
}
# Runs with page scripts disabled; only the dictionary text is evaluated.
BAKE = r"""([slug, desc]) => {
  const d = document, src = [...d.scripts].map(s => s.textContent).find(t => t.includes('var RU={'));
  const from = src.indexOf('var RU={'), end = src.indexOf('\n};', from) + 3;
  const extra = (src.match(/^RU\[.*$/m) || [''])[0];
  const RU = new Function(src.slice(from, end) + '\n' + extra + '\nreturn RU;')();
  const title = src.match(/\bd\.title=(["'])(.*?)\1/)[2];
  const url = 'https://alvovsky.ru/ru/' + slug + '/', missing = [];
  d.querySelectorAll('[data-i18n]').forEach(n => { const k = n.dataset.i18n; RU[k] != null ? n.innerHTML = RU[k] : missing.push(k); });
  d.querySelectorAll('[data-i18n-href]').forEach(n => { const k = n.getAttribute('data-i18n-href'); RU[k] ? n.setAttribute('href', RU[k]) : missing.push(k); });
  d.querySelectorAll('[data-ru]').forEach(n => { n.textContent = n.dataset.ru; n.removeAttribute('data-ru'); });
  const pay = (src.match(/var TRIBUTE_URL\s*=\s*"([^"]+)"/) || [])[1];
  if (pay) { d.querySelectorAll('.cta').forEach(a => a.setAttribute('href', pay)); d.querySelectorAll('.soon').forEach(n => n.hidden = true); }
  d.documentElement.lang = 'ru'; d.title = title;
  const set = (q, a, v) => d.querySelector(q).setAttribute(a, v);
  set('link[rel=canonical]', 'href', url); set('meta[property="og:url"]', 'content', url);
  set('meta[property="og:title"]', 'content', title);
  set('meta[name=description]', 'content', desc); set('meta[property="og:description"]', 'content', desc);
  d.querySelector('meta[property="og:url"]').insertAdjacentHTML('afterend', '\n<meta property="og:locale" content="ru_RU">');
  d.querySelectorAll('link[rel=preload][as=font]').forEach(l => l.setAttribute('href', l.getAttribute('href').replace('-latin.', '-cyrillic.')));
  return { html: '<!DOCTYPE html>\n' + d.documentElement.outerHTML + '\n', missing };
}"""

stale = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_context(java_script_enabled=False).new_page()
    page.route("**/*", lambda r: r.abort())
    for slug, desc in DESC.items():
        source = (ROOT / slug / "index.html").read_text()
        # <noscript><div> inside <head> is re-parented when scripts are off, so Metrika bypasses the parser
        metrika = re.search(r"<!-- metrika:start -->.*?<!-- metrika:end -->", source, re.S)
        if metrika:
            source = source.replace(metrika[0], "<!-- metrika -->")
        page.set_content(source, wait_until="commit")
        res = page.evaluate(BAKE, [slug, desc])
        if metrika:
            res["html"] = res["html"].replace("<!-- metrika -->", metrika[0])
        res["html"] = seo(res["html"], slug)
        out = ROOT / "ru" / slug / "index.html"
        if not out.exists() or out.read_text() != res["html"]:
            stale.append(slug)
            if "--check" not in sys.argv:
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(res["html"])
        print(slug, "missing keys:", res["missing"] or "none")
    browser.close()
print("changed:", stale or "none")
sys.exit(bool(stale) and "--check" in sys.argv)
