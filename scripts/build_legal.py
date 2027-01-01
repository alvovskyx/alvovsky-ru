"""Render /privacy/, /consent/ and /oferta/ (one text for alvovsky.ru and atlas.alvovsky.ru). Then run metrika_inject.py."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = "1 января 2027 года"
WHO = "Альвовский Иван Константинович, Санкт-Петербург"
MAIL = '<a href="mailto:i@alvovsky.ru?subject=%D0%9F%D0%B5%D1%80%D1%81%D0%BE%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5%20%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5">i@alvovsky.ru</a>'
YA = "ООО «ЯНДЕКС» (ОГРН 1027700229193, 119021, Москва, ул. Льва Толстого, 16)"
MAIL_BUY = '<a href="mailto:i@alvovsky.ru?subject=%D0%9F%D0%BE%D0%BA%D1%83%D0%BF%D0%BA%D0%B0">i@alvovsky.ru</a>'
DATA = ["cookie и номер браузера, который создаёт Метрика", "IP-адрес и примерный город", "браузер, операционная система, размер экрана, язык", "откуда пришли, какие страницы открыли и сколько там пробыли", "клики, прокрутка, движения мыши и запись действий на странице (Вебвизор)"]
INN = "784001522303"
GOODS = [("TokenFixer", "tokenfixer", "7 000 ₽"), ("JobFixer", "jobfixer", "7 000 ₽"), ("MediaFixer", "mediafixer", "7 000 ₽"), ("YTFixer", "ytfixer", "7 000 ₽"), ("AnalystFixer", "analystfixer", "690 ₽")]
ul = lambda xs: "<ul class=\"list\">" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
PAGES = {
"privacy": ("Политика обработки персональных данных", "Какие данные собирают alvovsky.ru и atlas.alvovsky.ru, зачем и как от этого отказаться.", [
 ("Кто отвечает", f"<p>Оператор: {WHO}. Связь: {MAIL}. Политика действует для сайтов alvovsky.ru и atlas.alvovsky.ru с {DATE}.</p>"),
 ("Статистика посещений", f"<p>Только если вы нажали «Согласен», на сайтах включается Яндекс Метрика. Она получает:</p>{ul(DATA)}<p>Цель: понять, какие страницы полезны, и исправить неудобные. Основание: ваше <a href=\"/consent/\">согласие</a>. По поручению оператора данные обрабатывает {YA}. Без согласия Метрика не загружается, сайты работают так же.</p><p>На странице разбора логов запись действий выключена, на странице проверки соединения Метрики нет.</p>"),
 ("Письма", "<p>Если вы пишете на почту, оператор видит адрес, имя в подписи и текст письма. Они нужны, чтобы ответить и выполнить договорённость. Почта работает на Apple iCloud, её серверы могут находиться за пределами России. Не присылайте документы и сведения, которые не нужны для ответа. Переписка удаляется по вашей просьбе, если закон не требует её хранить.</p>"),
 ("Покупки", "<p>При покупке оператор видит то, что передаёт сервис оплаты: имя или номер аккаунта, почту, если вы её указали, товар и сумму. Эти данные нужны, чтобы передать файлы, чек и вернуть деньги, то есть исполнить <a href=\"/oferta/\">договор</a>.</p>"),
 ("Что остаётся в браузере", "<p>Ваш выбор про cookie хранится год и действует на обоих сайтах. В браузере лежат также цвет темы, настройки атласа и число ваших визитов в атлас. Атлас считает чтение страниц и без Метрики: без номера читателя и без IP-адреса в записях.</p>"),
 ("Сторонние службы", "<p>Сайты размещены у Vercel Inc. (США): как любой хостинг, он видит технические запросы, включая IP-адрес. Страница проверки соединения по своему назначению обращается к сторонним адресам, они видят ваш IP. Оплата проходит на Tribute или в Telegram по их правилам, данные карты оператор не получает.</p>"),
 ("Сроки и защита", "<p>Данные статистики обрабатываются до отзыва согласия, но не дольше года с последнего визита. Данные о покупке хранятся столько, сколько нужно для исполнения договора и налогового учёта. Передача идёт по шифрованному соединению, доступ к отчётам только у оператора. Данные не продаются, решений о человеке по ним не принимается.</p>"),
 ("Ваши права", f"<p>Отказаться от Метрики: <a href=\"/consent/\" data-consent>открыть выбор про cookie</a> и нажать «Отказаться». Cookie Метрики сразу удалятся. Узнать, какие данные обрабатываются, исправить их или удалить: письмо на {MAIL}, ответ в течение 10 рабочих дней. Жалобу можно подать в Роскомнадзор или в суд.</p>"),
 ("In English", "<p lang=\"en\">Yandex Metrica (cookies, IP address, device, pages viewed, clicks and session recording) loads only after you agree, and is used to improve the pages. You can withdraw at any time with the Cookies link in the footer. Email goes through Apple iCloud; the sites are hosted by Vercel. Operator: Ivan Alvovsky, i@alvovsky.ru.</p>")]),
"oferta": ("Оферта и возврат денег", "Кто продаёт цифровые пакеты на alvovsky.ru, что вы получаете, как вернуть деньги и получить чек.", [
 ("Продавец", f"<p>Альвовский Иван Константинович, самозанятый (плательщик налога на профессиональный доход), ИНН {INN}, Санкт-Петербург. Связь: {MAIL_BUY}. Оферта действует с {DATE}.</p>"),
 ("Что продаётся", "<p>Цифровые пакеты: PDF-инструкция и архив с файлами. Состав, требования и ограничения описаны на странице каждого пакета.</p>" + ul([f'<a href="/ru/{s}/">{n}</a>, {p}' for n, s, p in GOODS]) + "<p>Цена полная, платёж один, подписки нет. Сторонние программы и сервисы, с которыми работает пакет, в цену не входят.</p>"),
 ("Договор и оплата", "<p>Договор заключён, когда вы оплатили пакет. Оплатить можно картой, через СБП или звёздами Telegram. Деньги принимает сервис Tribute или Telegram, данные карты продавец не видит.</p>"),
 ("Передача файлов", f"<p>Ссылка на файлы приходит сразу после оплаты туда, где вы платили. Не пришла в течение часа: напишите на {MAIL_BUY}, пришлю файлы или верну деньги.</p>"),
 ("Возврат денег", "<p>Полный возврат, если:</p>" + ul(["вы передумали и ещё не скачали файлы", "файлы не пришли или не открываются", "пакет не соответствует описанию на странице или не работает по инструкции, и я не смог это исправить"]) + f"<p>Напишите на {MAIL_BUY}: что купили, когда и что случилось. Отвечу в течение 3 рабочих дней, деньги верну не позже 10 дней после вашего требования, тем же способом, каким вы платили. Эти условия не ограничивают права, которые даёт вам закон «О защите прав потребителей».</p>"),
 ("Чек", f"<p>На каждую покупку формируется чек самозанятого в приложении «Мой налог». Он передаётся в электронном виде. Если чек не пришёл, напишите на {MAIL_BUY}.</p>"),
 ("Как можно пользоваться", "<p>Пакет можно ставить на свои устройства, менять под себя и использовать в работе, в том числе за деньги. Перепродавать и публиковать сами файлы нельзя.</p>"),
 ("Споры", "<p>Сначала напишите мне, большинство вопросов решается письмом. Если не договорились, спор рассматривает суд, потребитель выбирает суд по закону.</p>"),
 ("In English", f"<p lang=\"en\">Seller: Ivan Alvovsky, self-employed in Russia, tax ID {INN}, i@alvovsky.ru. You buy a PDF guide and an archive of files, one payment, no subscription. Full refund if you have not downloaded the files yet, if they do not arrive or open, or if the pack does not match its description or does not work and I cannot fix it. Write to i@alvovsky.ru; refunds are made within 10 days. You may install and adapt the files for your own work, but not resell or publish them. The Russian text prevails.</p>")]),
"consent": ("Согласие на обработку данных о посещении", "Текст согласия на cookie и Яндекс Метрику для alvovsky.ru и atlas.alvovsky.ru.", [
 ("Согласие", f"<p>Нажимая «Согласен» в окне про cookie, я свободно, своей волей и в своём интересе разрешаю оператору ({WHO}, i@alvovsky.ru) обрабатывать данные о моих посещениях alvovsky.ru и atlas.alvovsky.ru.</p>"),
 ("Какие данные", ul(DATA)),
 ("Зачем", "<p>Статистика посещений и улучшение страниц.</p>"),
 ("Что с ними делают", f"<p>Сбор, запись, систематизация, накопление, хранение, уточнение, извлечение, использование, передача Яндексу, обезличивание, блокирование, удаление и уничтожение, с помощью Яндекс Метрики. По поручению оператора данные обрабатывает {YA}.</p>"),
 ("Срок и отзыв", f"<p>Согласие действует год или до отзыва. Отозвать: <a href=\"/consent/\" data-consent>открыть выбор</a> и нажать «Отказаться», либо написать на {MAIL}. Отказ не ограничивает доступ к сайтам.</p><p>Подробнее: <a href=\"/privacy/\">политика обработки персональных данных</a>.</p>"),
 ("In English", "<p lang=\"en\">By choosing “Agree” you allow Ivan Alvovsky to process data about your visits (cookies, IP address, device, pages, clicks, session recording) with Yandex Metrica, to measure and improve the pages, for one year or until you withdraw. Refusing does not limit access.</p>")]),
}
for slug, (h1, desc, parts) in PAGES.items():
    body = "".join(f'<section class="sec"><div class="label"><b>{h}</b></div><div>{t}</div></section>\n' for h, t in parts)
    (ROOT / slug).mkdir(exist_ok=True)
    (ROOT / slug / "index.html").write_text(f'''<!DOCTYPE html>
<html lang="ru"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h1} | alvovsky.ru</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://alvovsky.ru/{slug}/">
<meta name="theme-color" content="#000000">
<link rel="icon" href="/favicon.ico?v=7" sizes="48x48">
<link rel="icon" href="/favicon.svg?v=7" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=7">
<script>try{{if(localStorage.getItem('alv-theme')==='light')document.documentElement.dataset.theme='light'}}catch(e){{}}</script>
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/assets/site.css?v=3">
<style>.sec p,.sec ul{{max-width:44em}}.phead h1{{max-width:20em}}</style>
</head>
<body>
<a class="skip" href="#main">К содержимому</a>
<div class="wrap">
 <nav class="top">
  <a class="me" href="/ru/">Иван Альвовский</a>
  <div class="links"><a href="/ru/#work">Работы</a><a href="/ru/#tools">Инструменты</a><a href="https://atlas.alvovsky.ru/atlas">Атлас прогнозов</a></div>
  <div class="end"><button id="theme" type="button" data-dark="Dark" data-light="Light">Light</button></div>
 </nav>
<main id="main">
 <header class="phead"><h1>{h1}</h1><p>{desc}</p></header>
{body}</main>
 <footer class="bot">
  <span>Иван Альвовский, 2027</span><span class="sp"></span>
  <a href="/ru/">На главную</a><a href="mailto:i@alvovsky.ru">i@alvovsky.ru</a>
 </footer>
</div>
<script src="/assets/site.js?v=1"></script>
</body></html>
''')
