"""Search markup shared by metrika_inject.py and build_ru.py: Product data on sales pages, large link preview everywhere."""
import html as H, json, re

PRICE = {"tokenfixer": 7000, "jobfixer": 7000, "mediafixer": 7000, "ytfixer": 7000, "analystfixer": 690}

def seo(page, slug):
    page = re.sub(r"<!-- seo:start -->.*?<!-- seo:end -->\n?", "", page, flags=re.S)
    one = lambda rx: H.unescape(re.search(rx, page, re.S)[1]).replace("\u00a0", " ")
    add = "" if "twitter:card" in page or "og:image" not in page else '<meta name="twitter:card" content="summary_large_image">'
    if slug in PRICE:
        url, title = one(r'rel="canonical" href="(.*?)"'), one(r"<title>(.*?)</title>")
        seller = {"@type": "Person", "@id": "https://alvovsky.ru/#person", "name": "Ivan Alvovsky", "url": "https://alvovsky.ru/"}
        data = {"@context": "https://schema.org", "@type": "Product", "name": title, "description": one(r'name="description" content="(.*?)"'),
                "url": url, "image": "https://alvovsky.ru/og-image.png", "category": "Digital download", "brand": {"@type": "Brand", "name": "Alvovsky"},
                "offers": {"@type": "Offer", "price": PRICE[slug], "priceCurrency": "RUB", "availability": "https://schema.org/InStock", "url": url, "seller": seller}}
        add += '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
    return page.replace("</head>", f"<!-- seo:start -->{add}<!-- seo:end -->\n</head>", 1) if add else page
