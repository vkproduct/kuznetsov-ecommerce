import json, os, shutil, html
from data import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "public")
IMG_KEEP = os.path.join(OUT, "img")
for x in os.listdir(OUT) if os.path.isdir(OUT) else []:
    if x != "img": shutil.rmtree(os.path.join(OUT, x)) if os.path.isdir(os.path.join(OUT, x)) else os.remove(os.path.join(OUT, x))
os.makedirs(OUT, exist_ok=True)
E = html.escape

def usd(rub):
    return max(20, round(rub / 85 / 5) * 5)

def price(rub, lang):
    return f"{rub:,} ₽".replace(",", " ")

T = {
 "ru": {"paths_t": "Как можно работать", "p1": "Есть конкретная задача — делаю её под ключ с понятным результатом и фиксированной ценой: магазин, аналитика, ТЗ.", "p1go": "Выбрать услугу", "p2h": "Комплексное сотрудничество", "p2": "Нужен постоянный рост магазина — беру на себя развитие продукта и проекта: функционал, конверсия, подрядчики, цифры. Ежемесячно.", "p2go": "Смотреть форматы", "svc_sub": "Отдельные задачи с понятным результатом. Подробности и стоимость — на странице каждой услуги.", "home": "Главная", "services": "Разовые услуги", "formats": "Сотрудничество", "portfolio": "Портфолио", "about": "Обо мне", "contact": "Контакты",
        "from": "от", "order": "Обсудить проект", "more": "Подробнее", "includes": "Что входит", "packages": "Пакеты и цены",
        "faq": "Частые вопросы", "other": "Другие услуги", "name": "Имя", "contact_f": "Telegram или email", "msg": "Расскажите о задаче",
        "send": "Отправить", "sent": "Спасибо! Отвечу в течение дня.", "err": "Не отправилось. Напишите в Telegram.",
        "consent": "Отправляя форму, вы соглашаетесь на обработку данных для ответа на заявку.",
        "eyebrow": "E-commerce · Продукт · Аналитика", "legal": "Все упомянутые на сайте названия компаний, брендов, товарные знаки, знаки обслуживания, логотипы и изображения являются собственностью их правообладателей. Они используются исключительно в информационных целях — для описания профессионального опыта автора, полученного в рамках работы над проектами в качестве сотрудника или подрядчика. Упоминание не означает, что правообладатели являются партнёрами, спонсорами или заказчиками Kuznetsov Ecommerce Studio, одобряют её услуги или как-либо связаны с ней. Сайт не является официальным представительством ни одного из упомянутых брендов. Скриншоты проектов приведены для иллюстрации выполненных работ и могут не отражать их текущий вид. Если вы правообладатель и считаете, что материалы на сайте нарушают ваши права, напишите на {EMAIL} — материал будет скорректирован или удалён в кратчайший срок. Информация о ценах носит ознакомительный характер и не является публичной офертой.", "svc_path": "uslugi", "switch": "EN", "prefix": "", "lead": "Фрилансер в e-commerce: создание и развитие интернет-магазинов, аудит, аналитика"},
 "en": {"paths_t": "How we can work", "p1": "You have a specific task — I deliver it end to end with a clear result and a fixed price: store, analytics, specs.", "p1go": "Choose a service", "p2h": "Ongoing partnership", "p2": "You need continuous growth — I take ownership of product and project: features, conversion, contractors, numbers. Monthly.", "p2go": "See formats", "svc_sub": "Individual tasks with a clear outcome. Details and pricing on each service page.", "home": "Home", "services": "One-off services", "formats": "Partnership", "portfolio": "Portfolio", "about": "About", "contact": "Contact",
        "from": "from", "order": "Discuss a project", "more": "Learn more", "includes": "What's included", "packages": "Packages & pricing",
        "faq": "FAQ", "other": "Other services", "name": "Name", "contact_f": "Telegram or email", "msg": "Tell me about your project",
        "send": "Send", "sent": "Thanks! I'll reply within a day.", "err": "Something went wrong. Message me on Telegram.",
        "consent": "By submitting you agree to the processing of your data to reply to your request.",
        "eyebrow": "E-commerce · Product · Analytics", "legal": "All company names, brands, trademarks, service marks, logos and images mentioned on this website are the property of their respective owners. They are used for informational purposes only, to describe the author's professional experience gained while working on these projects as an employee or contractor. Their use does not imply that the owners are partners, sponsors or clients of Kuznetsov Ecommerce Studio, endorse its services, or are affiliated with it in any way. This website is not an official representative of any of the brands mentioned. Project screenshots illustrate work performed and may not reflect the current state of those products. If you are a rights holder and believe any material here infringes your rights, please contact {EMAIL} and it will be corrected or removed promptly. Prices are for reference only and do not constitute a public offer.", "svc_path": "services", "switch": "RU", "prefix": "/en", "lead": "Freelance e-commerce product manager: store development, growth, audits and analytics"},
}

def svc_url(s, lang):
    return f"/uslugi/{s['slug']}/" if lang == "ru" else f"/en/services/{s['en_slug']}/"

ROBOTS = '<meta name="robots" content="noindex, nofollow">\n' if NOINDEX else ""

def page(lang, path, alt_path, title, desc, body, schema, og_type="website"):
    t = T[lang]
    nav = "".join(f'<a href="{t["prefix"]}/#{a}">{t[k]}</a>' for k, a in [("services", "services"), ("formats", "formats"), ("portfolio", "portfolio"), ("about", "about"), ("contact", "contact")])
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in schema)
    return f"""<!DOCTYPE html>
<html lang="{lang}" class="no-js">
<script>document.documentElement.className="js"</script>
<head>
<meta charset="utf-8">
{ROBOTS}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<link rel="alternate" hreflang="ru" href="{DOMAIN}{path if lang=='ru' else alt_path}">
<link rel="alternate" hreflang="en" href="{DOMAIN}{path if lang=='en' else alt_path}">
<link rel="alternate" hreflang="x-default" href="{DOMAIN}{path if lang=='ru' else alt_path}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/img/og.jpg">
<meta property="og:locale" content="{'ru_RU' if lang=='ru' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/manrope-cyrillic-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/manrope-cyrillic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/style.css">
{ld}
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){{
        m[i]=m[i]||function(){{(m[i].a=m[i].a||[]).push(arguments)}};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {{if (document.scripts[j].src === r) {{ return; }}}}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    }})(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=114911260', 'ym');

    ym(114911260, 'init', {{ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true}});
    window.YM_ID = 114911260;
</script>
<!-- /Yandex.Metrika counter -->
</head>
<body>
<noscript><div><img src="https://mc.yandex.ru/watch/114911260" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<header class="top"><div class="wrap row">
<a class="logo" href="{t['prefix']}/" aria-label="{BRAND}"><span class="lw">Kuznetsov</span><span class="ls" aria-hidden="true"><i>E</i><i>C</i><i>O</i><i>M</i><i>M</i><i>E</i><i>R</i><i>C</i><i>E</i><i>&nbsp;</i><i>S</i><i>T</i><i>U</i><i>D</i><i>I</i><i>O</i></span></a>
<nav>{nav}<a class="lang" href="{alt_path}" hreflang="{'en' if lang=='ru' else 'ru'}">{t['switch']}</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
<p class="legal">{t['legal'].replace('{EMAIL}', f'<a href="mailto:{EMAIL}">{EMAIL}</a>')}</p>
<p>© 2026 {BRAND} · Vadim Kuznetsov · <a href="{TELEGRAM}" rel="noopener">Telegram</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{KWORK}" rel="noopener">Kwork</a></p>
</div></footer>
<script src="/js/form.js" defer></script>
</body>
</html>"""

def form(lang):
    t = T[lang]
    return f"""<section id="contact" class="sec alt"><div class="wrap narrow">
<h2>{t['contact']}</h2>
<p class="muted">{'Опишите задачу — отвечу в течение рабочего дня и предложу формат работы.' if lang=='ru' else 'Describe your task and I will reply within one business day.'}</p>
<form class="form" action="{FORM_ENDPOINT}" method="POST" data-ok="{E(t['sent'])}" data-err="{E(t['err'])}">
<label>{t['name']}<input name="name" required autocomplete="name"></label>
<label>{t['contact_f']}<input name="contact" required></label>
<label>{t['msg']}<textarea name="message" rows="5" required></textarea></label>
<input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off">
<input type="hidden" name="lang" value="{lang}">
<button class="btn" type="submit">{t['send']}</button>
<p class="small muted">{t['consent']}</p>
<p class="status" role="status"></p>
</form>
<p class="links"><a class="btn ghost" href="{TELEGRAM}" rel="noopener">Telegram</a> <a class="btn ghost" href="mailto:{EMAIL}">Email</a> <a class="btn ghost" href="{KWORK}" rel="noopener">Kwork</a></p>
</div></section>"""

def person(lang):
    return {"@context": "https://schema.org", "@type": "Person", "name": "Vadim Kuznetsov",
            "alternateName": "Вадим Кузнецов", "url": DOMAIN,
            "jobTitle": "E-commerce Product Manager" if lang == "en" else "Продакт-менеджер в e-commerce",
            "knowsAbout": ["e-commerce", "1С-Битрикс", "Shop-Script", "Shopify", "Google Analytics 4", "Яндекс Метрика", "marketplace"],
            "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "Google Analytics Certification"}, {"@type": "EducationalOccupationalCredential", "name": "Microsoft AI Product Management Professional Certificate"}, {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "MBA in Marketing"}],
            "sameAs": [TELEGRAM, KWORK]}


FORMATS = {
 "ru": {"title": "Комплексное сотрудничество", "intro": "Три формата сотрудничества для собственников интернет-магазинов. Основная часть вознаграждения в «Партнёрстве в росте» зависит от результата: я зарабатываю больше, только когда больше зарабатываете вы.",
   "note": "Штатные менеджер по продукту и менеджер проекта обходятся в 250–400 тыс. ₽ в месяц плюс налоги и найм. Здесь — экспертиза уровня официальных магазинов мировых брендов без найма.",
   "items": [
    {"name": "Сопровождение", "tag": "Регулярное развитие", "price": "90 000 ₽", "per": "в месяц", "term": "от 3 месяцев", "for": "Нужна постоянная команда развития без найма в штат.",
     "pts": ["До 30 часов в месяц", "Новый функционал, интеграции, автоматизация", "Постановка задач и контроль подрядчиков", "Еженедельный созвон и ежемесячный отчёт"], "rec": False, "amount": 90000},
    {"name": "Партнёрство в росте", "tag": "Рекомендую", "price": "70 000 ₽", "per": "в месяц + 7% от прироста выручки", "term": "от 6 месяцев", "for": "Хотите расти и платить за результат, а не за часы.",
     "pts": ["Всё, что входит в «Сопровождение»", "Ответственность за рост конверсии и среднего чека", "Прирост считается к базе за 3–6 месяцев с учётом сезонности", "Бонус начисляется только с прироста — если роста нет, вы платите только фикс", "Прозрачный ежемесячный отчёт: база, факт, прирост"], "rec": True, "amount": 70000},
    {"name": "Рост конверсии", "tag": "Пилотный проект", "price": "180 000 ₽", "per": "фиксированная цена за проект", "for": "Находим, где магазин теряет деньги, и сразу исправляем самое прибыльное. Не отчёт в стол, а внедрённые изменения и цифры до и после.",
     "pts": ["Разбор воронки, аналитики и поведения покупателей: где и почему уходят деньги", "Список проблем с оценкой, сколько выручки теряет каждая", "Внедряем самые прибыльные улучшения: карточка, корзина, оформление заказа, допродажи", "Настраиваем аналитику, чтобы рост был виден в цифрах", "Отчёт: конверсия и выручка до и после, план дальнейшего развития", "Стоимость засчитывается, если продолжаем в «Партнёрстве в росте»"], "rec": False, "amount": 180000}]},
 "en": {"title": "Ongoing partnership", "intro": "Three ways to work together. In Growth Partnership most of my reward depends on results: I earn more only when you do.",
   "note": "An in-house product manager costs far more plus taxes and hiring. Here you get the expertise behind official stores of global brands without hiring.",
   "items": [
    {"name": "Retainer", "tag": "Ongoing development", "price": "90 000 ₽", "per": "per month", "term": "3 months minimum", "for": "You need a steady growth team without hiring.",
     "pts": ["Up to 30 hours a month", "New features, integrations, automation", "Contractor management", "Weekly call and monthly report"], "rec": False, "amount": 90000},
    {"name": "Growth Partnership", "tag": "Recommended", "price": "70 000 ₽", "per": "per month + 7% of revenue growth", "term": "6 months minimum", "for": "You want to grow and pay for results, not hours.",
     "pts": ["Everything in Retainer", "Ownership of conversion and AOV growth", "Growth measured vs a seasonally adjusted 3–6 month baseline", "The fee applies only to growth — no growth, you pay only the fixed fee", "Transparent monthly report"], "rec": True, "amount": 70000},
    {"name": "Conversion Boost", "tag": "Pilot project", "price": "180 000 ₽", "per": "fixed project price", "for": "We find where your store loses money and fix the most profitable issues right away. Not a report for the drawer, but shipped changes with before/after numbers.",
     "pts": ["Funnel, analytics and behaviour review: where and why revenue leaks", "A list of issues, each with an estimate of lost revenue", "Ship the most profitable fixes: product page, cart, checkout, upsells", "Analytics set up so the growth is measurable", "Before/after conversion and revenue report plus a growth roadmap", "Fully credited if we continue with Growth Partnership"], "rec": False, "amount": 180000}]},
}

def formats(L):
    F = FORMATS[L]; t = T[L]
    cards = "".join(f"""<div class="fmt{' rec' if it['rec'] else ''}"><p class="tag">{E(it['tag'])}</p><h3>{E(it['name'])}</h3><p class="fp">{it['price']}</p><p class="per">{E(it['per'])}</p><p class="for">{E(it['for'])}</p><ul>{''.join(f'<li>{E(x)}</li>' for x in it['pts'])}</ul><a class="btn{'' if it['rec'] else ' ghost'}" href="#contact">{t['order']}</a></div>""" for it in F["items"])
    return f"""<section id="formats" class="sec dark-sec"><div class="wrap"><div class="sec-head"><h2><span class="kicker">02</span>{F['title']}</h2><p class="sub">{E(F['intro'])}</p></div><div class="fmts">{cards}</div><p class="fnote">{E(F['note'])} <a href="{SUPPORT[L]['path']}">{SUPPORT[L]['name']} →</a></p></div></section>"""

def home(lang):
    t = T[lang]; L = lang
    if L == "ru":
        h1 = "Создание и развитие интернет-магазинов, которые <em>продают</em>"
        sub = "15+ лет в e-commerce. Строил и развивал официальные магазины Tefal, Moulinex, Nestlé Purina, Nintendo, Hansgrohe. Сейчас создаю маркетплейс с нуля для суперприложения Namba One."
        title = "Создание интернет-магазина под ключ, поддержка и развитие — Kuznetsov Ecommerce"
        desc = "Создание интернет-магазина под ключ на 1С-Битрикс, Shop-Script и Shopify, поддержка и развитие магазина, настройка Яндекс Метрики и GA4, создание маркетплейса. 15+ лет в e-commerce: Tefal, Nintendo, Nestlé."
        about = """<p>Больше 15 лет занимаюсь e-commerce и продакт-менеджментом, есть MBA в маркетинге. В роли Project и Product Manager запускал и развивал официальные интернет-магазины Tefal, Moulinex, Nestlé Purina, Nintendo, Hansgrohe, Mavi, Alpika, а также магазин «Акватории» — одного из ведущих дистрибьюторов сантехники в Казахстане.</p>
<p>Сейчас строю маркетплейс с нуля в мобильном суперприложении Namba One. Раньше был сооснователем студии решений для продавцов на Shopify и Ecwid с рынком в США — студию купил крупный игрок рынка. Имею официальные профессиональные сертификаты Microsoft AI Product Management и Google Analytics.</p>
<p>Работаю удалённо с заказчиками из России, Казахстана, Кыргызстана, Узбекистана и других стран.</p>"""
        lead = "15 лет строю e-commerce для <em>мировых брендов</em>. Теперь — для вашего бизнеса."
        stats = [("15+", "лет в e-commerce"), ("10", "официальных интернет-магазинов западных брендов, дистрибьюторской компании, международного маркетплейса и премиального ресторана"), ("MBA", "в маркетинге, а также официальные профессиональные сертификаты Microsoft AI Product Management и Google Analytics")]
    else:
        h1 = "Building and growing online stores that <em>sell</em>"
        sub = "15+ years in e-commerce. Built and grew official stores for Tefal, Moulinex, Nestlé Purina, Nintendo and Hansgrohe. Now building a marketplace from scratch for the Namba One super app."
        title = "E-commerce Store Development, Support & Growth — Kuznetsov Ecommerce Studio"
        desc = "Freelance e-commerce expert with 15+ years: store development, growth, audits, GA4 setup and product specs. Tefal, Nintendo, Nestlé Purina."
        about = """<p>15+ years in e-commerce and product management, MBA in Marketing. As Project and Product Manager I launched and grew official online stores for Tefal, Moulinex, Nestlé Purina, Nintendo, Hansgrohe, Mavi, Alpika and Aquatoria, a leading plumbing distributor in Kazakhstan.</p>
<p>Today I'm building a marketplace from scratch inside the Namba One super app. Previously I co-founded a studio building tools for Shopify and Ecwid merchants in the US, later acquired by a major market player. Official professional certificates in Microsoft AI Product Management and Google Analytics.</p>"""
        lead = "15 years building e-commerce for <em>global brands</em>. Now for your business."
        stats = [("15+", "years in e-commerce"), ("10", "official online stores of Western brands, a distribution company, an international marketplace and a premium restaurant"), ("MBA", "in Marketing, plus official professional certificates in Microsoft AI Product Management and Google Analytics")]
    cards = "".join(f"""<a class="item" href="{svc_url(s,L)}"><span class="n">{i:02d}</span><h3>{E(s[L]['name'])}</h3><p>{E(s[L]['short'])}</p><span class="p">{price(s['price'],L) if s.get('show_price') else ''}{('<small>' + s['price_note'][L] + '</small>') if s.get('price_note') else ''}</span><span class="ar">→</span></a>""" for i, s in enumerate(SERVICES, 1))
    port = "".join(f"""<article class="case"><img src="/img/portfolio/{p['id']}.webp" alt="{E(p[L][0])} — {E(p[L][1])}" loading="lazy" width="800" height="600"><div><h3>{E(p[L][0])}</h3><p class="muted">{E(p[L][1])}</p><p>{E(p[L][2])}</p></div></article>""" for p in PORTFOLIO)
    st = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in stats)
    body = f"""<section class="hero dark"><div class="wrap">
<p class="eyebrow">{t['eyebrow']}</p>
<h1>{h1}</h1>
<p class="sub">{sub}</p>
<div class="cta"><a class="btn" href="#contact">{t['order']}</a><a class="btn ghost" href="#services">{t['services']}</a></div>
<div class="stats">{st}</div>
<p class="brands">{''.join(f'<span>{E(b)}</span>' for b in BRANDS)}</p>
</div></section>
<section id="paths" class="sec paths-sec"><div class="wrap"><div class="sec-head"><h2>{t['paths_t']}</h2></div><div class="paths">
<a class="path" href="#services"><span class="kicker">01</span><h3>{t['services']}</h3><p>{t['p1']}</p><span class="go">{t['p1go']} →</span></a>
<a class="path rec" href="#formats"><span class="kicker">02</span><h3>{t['p2h']}</h3><p>{t['p2']}</p><span class="go">{t['p2go']} →</span></a>
</div></div></section>
<section id="services" class="sec"><div class="wrap"><div class="sec-head"><h2><span class="kicker">01</span>{t['services']}</h2><p class="sub">{t['svc_sub']}</p></div><div class="svc">{cards}</div></div></section>
{formats(L)}
<section id="portfolio" class="sec alt"><div class="wrap"><div class="sec-head"><h2><span class="kicker">03</span>{t['portfolio']}</h2></div><div class="cases">{port}</div></div></section>
<section id="about" class="sec"><div class="wrap"><div class="sec-head"><h2><span class="kicker">04</span>{t['about']}</h2></div><!--noindex--><noindex><div class="about" data-nosnippet data-about="/private/about-{L}.json" aria-live="polite"></div></noindex><!--/noindex--></div></section>
{form(L)}"""
    os.makedirs(f"{OUT}/private", exist_ok=True)
    json.dump({"html": f'<p class="lead">{lead}</p><div>{about}</div>'}, open(f"{OUT}/private/about-{L}.json", "w"), ensure_ascii=False)
    path = "/" if L == "ru" else "/en/"
    alt = "/en/" if L == "ru" else "/"
    offers = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": BRAND, "url": DOMAIN + path,
              "areaServed": ["RU", "KZ", "KG", "UZ"], "founder": {"@type": "Person", "name": "Vadim Kuznetsov"},
              "hasOfferCatalog": {"@type": "OfferCatalog", "name": t["services"], "itemListElement": [{"@type": "Offer", "name": it["name"], "price": it["amount"], "priceCurrency": "RUB", "description": it["per"]} for it in FORMATS[L]["items"]] + [
                  {"@type": "Offer", "price": s["price"], "priceCurrency": "RUB",
                   "itemOffered": {"@type": "Service", "name": s[L]["name"], "url": DOMAIN + svc_url(s, L)}} for s in SERVICES]}}
    return path, alt, page(L, path, alt, title, desc, body, [person(L), offers, {"@context": "https://schema.org", "@type": "WebSite", "url": DOMAIN, "name": BRAND, "inLanguage": L}])


SUPPORT = {
 "ru": {"path": "/uslugi/podderzhka-i-razvitie-internet-magazina/", "name": "Поддержка и развитие интернет-магазина",
   "title": "Поддержка и развитие интернет-магазина: ведение, доработка, аудит — Kuznetsov Ecommerce Studio",
   "desc": "Поддержка и развитие интернет-магазина на 1С-Битрикс, Shop-Script, Shopify: ведение, техническая поддержка и доработка, аудит интернет-магазина и рост конверсии. От 70 000 ₽ в месяц.",
   "h1": "Поддержка и развитие интернет-магазина",
   "intro": "Беру на себя ведение и развитие интернет-магазина как менеджер по продукту и проекту: доработки, новый функционал, интеграции, подрядчики и рост конверсии. Вы получаете результат в цифрах, а не часы работы.",
   "seo": [("Ведение интернет-магазина и техническая поддержка", ["Поддержка интернет-магазина — это не только исправление ошибок. Я отвечаю за развитие магазина: решаю, какие доработки интернет-магазина дадут больше выручки, ставлю задачи разработчикам и дизайнерам, проверяю результат в аналитике.", "Работаю с интернет-магазинами на 1С-Битрикс, Shop-Script, Shopify и других платформах, в том числе с поддержкой интернет-магазина на Битрикс и интеграцией с 1С."]),
           ("Аудит интернет-магазина и рост конверсии", ["Развитие интернет-магазина начинается с аудита: разбираю воронку, юзабилити, карточку товара, корзину и оформление заказа и нахожу места, где магазин теряет деньги.", "Затем внедряю самые прибыльные улучшения и измеряю результат. Так можно повысить конверсию интернет-магазина без увеличения рекламного бюджета."])],
   "faq": [("Чем поддержка отличается от развития интернет-магазина?", "Техническая поддержка чинит то, что сломалось. Развитие интернет-магазина — это ответственность за рост: какие доработки внедрять, в каком порядке и как это отражается на выручке."),
           ("Сколько стоит поддержка интернет-магазина?", "Сопровождение — 90 000 ₽ в месяц. Партнёрство в росте — 70 000 ₽ в месяц плюс 7% от прироста выручки. Проект «Рост конверсии» с аудитом и внедрением улучшений — 180 000 ₽."),
           ("Делаете аудит интернет-магазина отдельно?", "Аудит интернет-магазина входит в проект «Рост конверсии»: вместе с разбором проблем внедряю самые прибыльные улучшения и показываю результат в цифрах.")]},
 "en": {"path": "/en/services/ecommerce-support-and-growth/", "name": "E-commerce support & growth",
   "title": "Online Store Support, Development & Growth | Kuznetsov Ecommerce Studio",
   "desc": "Ongoing online store support and growth: development, improvements, store audits and conversion optimisation.",
   "h1": "Online store support and growth",
   "intro": "I take ownership of your store's growth as product and project manager: improvements, new features, integrations, contractors and conversion.",
   "seo": [], "faq": []},
}

def support_page(L):
    S = SUPPORT[L]; t = T[L]; alt = SUPPORT["en" if L == "ru" else "ru"]["path"]
    crumbs = f'<nav class="crumbs" aria-label="breadcrumbs"><a href="{t["prefix"]}/">{t["home"]}</a> › <span>{E(S["name"])}</span></nav>'
    seo = "".join(f'<section class="sec seo-text"><div class="wrap narrow"><h2>{E(h)}</h2>' + "".join(f"<p>{E(p)}</p>" for p in ps) + "</div></section>" for h, ps in S["seo"])
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in S["faq"])
    body = f"""<section class="hero small dark"><div class="wrap">{crumbs}<h1>{E(S['h1'])}</h1><p class="sub">{E(S['intro'])}</p><p class="cta"><a class="btn" href="#contact">{t['order']}</a></p></div></section>
{formats(L)}{seo}{f'<section class="sec"><div class="wrap narrow"><h2>{t["faq"]}</h2>{faq}</div></section>' if faq else ''}{form(L)}"""
    schema = [{"@context": "https://schema.org", "@type": "Service", "name": S["name"], "description": S["desc"], "url": DOMAIN + S["path"],
               "provider": {"@type": "Organization", "name": BRAND, "url": DOMAIN},
               "offers": [{"@type": "Offer", "name": it["name"], "price": it["amount"], "priceCurrency": "RUB", "description": it["per"]} for it in FORMATS[L]["items"]]},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": t["home"], "item": DOMAIN + t["prefix"] + "/"},
                  {"@type": "ListItem", "position": 2, "name": S["name"], "item": DOMAIN + S["path"]}]}]
    if S["faq"]:
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in S["faq"]]})
    return S["path"], alt, page(L, S["path"], alt, S["title"], S["desc"], body, schema)

import re as _re
def linkify(txt, L):
    def r(m):
        s = next(x for x in SERVICES if x['slug'] == m.group(1))
        return f'<a href="{svc_url(s, L)}">{m.group(2)}</a>'
    return _re.sub(r'\[\[([a-z0-9-]+)\|([^\]]+)\]\]', r, txt)

def service(s, lang):
    t = T[lang]; d = s[lang]; L = lang
    path = svc_url(s, L); alt = svc_url(s, "en" if L == "ru" else "ru")
    inc = "".join(f"<li>{E(x)}</li>" for x in d["includes"])
    pk = "".join(f"""<div class="pkg"><h3>{E(n)}</h3><p class="price">{price(p,L)}</p><p class="muted">{E(term)}</p><p>{E(txt)}</p><a class="btn" href="#contact">{t['order']}</a></div>""" for n, p, term, txt in d["packages"])
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in d["faq"])
    other = "".join(f'<li><a href="{svc_url(o,L)}">{E(o[L]["name"])}</a></li>' for o in SERVICES if o is not s)
    crumbs = f'<nav class="crumbs" aria-label="breadcrumbs"><a href="{t["prefix"]}/">{t["home"]}</a> › <a href="{t["prefix"]}/#services">{t["services"]}</a> › <span>{E(d["name"])}</span></nav>'
    proof = ("Опыт: официальные магазины Tefal, Moulinex, Nestlé Purina, Nintendo, Hansgrohe и маркетплейс Namba One." if L == "ru"
             else "Experience: official stores of Tefal, Moulinex, Nestlé Purina, Nintendo, Hansgrohe and the Namba One marketplace.")
    body = f"""<section class="hero small dark"><div class="wrap">{crumbs}
<h1>{E(d['h1'])}</h1><p class="sub">{E(d['intro'])}</p><p class="muted">{proof}</p>
<p class="cta"><a class="btn" href="#contact">{t['order']}</a> <span class="price inline">{'' if s.get('show_price') else t['from'] + ' '}{price(s['price'],L)}{(' <small>' + s['price_note'][L] + '</small>') if s.get('price_note') else ''}</span></p></div></section>
<section class="sec"><div class="wrap narrow"><h2>{t['includes']}</h2><ul class="check">{inc}</ul></div></section>
{''.join(f'<section class="sec seo-text"><div class="wrap narrow"><h2>{E(h)}</h2>' + ''.join(f'<p>{linkify(E(p), L)}</p>' for p in ps) + '</div></section>' for h, ps in d.get('seo', []))}
<section class="sec alt"><div class="wrap"><h2>{t['packages']}</h2><div class="grid three">{pk}</div></div></section>
{f'<section class="sec"><div class="wrap narrow"><h2>{t["faq"]}</h2>{faq}</div></section>' if faq else ''}
<section class="sec"><div class="wrap narrow"><h2>{t['other']}</h2><ul class="links-list">{other}</ul></div></section>
{form(L)}"""
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": d["name"], "description": d["desc"], "url": DOMAIN + path,
         "provider": {"@type": "Person", "name": "Vadim Kuznetsov", "url": DOMAIN},
         "areaServed": ["RU", "KZ", "KG", "UZ"],
         "offers": [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "RUB"} for n, p, _, _ in d["packages"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["home"], "item": DOMAIN + t["prefix"] + "/"},
            {"@type": "ListItem", "position": 2, "name": d["name"], "item": DOMAIN + path}]}]
    if d["faq"]:
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]})
    return path, alt, page(L, path, alt, d["title"], d["desc"], body, schema)

pages = [home("ru"), home("en"), support_page("ru"), support_page("en")] + [service(s, l) for s in SERVICES for l in ("ru", "en")]
urls = []
for path, alt, content in pages:
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(content)
    urls.append((path, alt))

# sitemap with hreflang
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for path, alt in urls:
    ru = path if not path.startswith("/en") else alt
    en = path if path.startswith("/en") else alt
    sm.append(f'<url><loc>{DOMAIN}{path}</loc><lastmod>2026-12-05</lastmod>'
              f'<xhtml:link rel="alternate" hreflang="ru" href="{DOMAIN}{ru}"/><xhtml:link rel="alternate" hreflang="en" href="{DOMAIN}{en}"/></url>')
sm.append("</urlset>")
open(f"{OUT}/sitemap.xml", "w").write("\n".join(sm))
open(f"{OUT}/robots.txt", "w").write("User-agent: *\nDisallow: /\n" if NOINDEX else f"User-agent: *\nDisallow: /private/\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
open(f"{OUT}/404.html", "w").write(page("ru", "/404.html", "/en/", "Страница не найдена", "Страница не найдена", '<section class="hero"><div class="wrap"><h1>Страница не найдена</h1><p><a class="btn" href="/">На главную</a></p></div></section>', []))

for sub in ("css", "js", "img/portfolio"):
    os.makedirs(f"{OUT}/{sub}", exist_ok=True)
shutil.copy(os.path.join(HERE, "style.css"), f"{OUT}/css/style.css")
shutil.copy(os.path.join(HERE, "form.js"), f"{OUT}/js/form.js")
shutil.copytree(os.path.join(HERE, "fonts"), f"{OUT}/fonts", dirs_exist_ok=True)
open(f"{OUT}/_redirects", "w").write("/uslugi/unit-ekonomika/ / 301\n/en/services/unit-economics/ /en/ 301\n/uslugi/nastrojka-analitiki/ /uslugi/nastrojka-google-analytics-4/ 301\n/uslugi/vedenie-internet-magazina/ /uslugi/podderzhka-i-razvitie-internet-magazina/ 301\n/uslugi/audit-internet-magazina/ /uslugi/podderzhka-i-razvitie-internet-magazina/ 301\n/uslugi/audit-kartochek-tovara/ /#formats 301\n/en/services/ecommerce-product-management/ /en/services/ecommerce-support-and-growth/ 301\n/en/services/ecommerce-audit/ /en/services/ecommerce-support-and-growth/ 301\n/en/services/marketplace-listing-audit/ /en/#formats 301\n")
open(f"{OUT}/_headers", "w").write("/private/*\n  X-Robots-Tag: noindex, nofollow, noarchive\n")
open(f"{OUT}/favicon.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0f0f0e"/><text x="32" y="44" font-family="Georgia,serif" font-size="34" fill="#f6f4ef" text-anchor="middle">K</text></svg>')
print(len(pages), "pages")
