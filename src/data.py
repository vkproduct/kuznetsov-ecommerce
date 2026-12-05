BRAND = "Kuznetsov Ecommerce Studio"
NOINDEX = False
DOMAIN = "https://kuznetsovecommerce.com"
FORM_ENDPOINT = "https://formspree.io/f/YOUR_FORM_ID"  # заменить
TELEGRAM = "https://t.me/YOUR_TELEGRAM"               # заменить
EMAIL = "hello@kuznetsovecommerce.com"                    # заменить при необходимости
KWORK = "https://kwork.ru/user/YOUR_LOGIN"            # заменить

BRANDS = ["Tefal", "Moulinex", "Nestlé Purina", "Nintendo", "Hansgrohe", "Mavi", "Alpika", "Акватория", "Namba One", "Peshi"]

# Услуги: slug, ru/en
SERVICES = [
 {"slug": "sozdanie-internet-magazina", "en_slug": "ecommerce-development", "price": 99000, "show_price": True,
  "ru": {"name": "Создание интернет-магазина под ключ",
         "short": "Магазин на 1С-Битрикс, Shop-Script, Shopify и других платформах, который доводит посетителя до покупки: каталог, корзина, оплата, доставка, аналитика.",
         "title": "Создание интернет-магазина под ключ на 1С-Битрикс, Shop-Script, Shopify — 99 000 ₽",
         "desc": "Разработка интернет-магазина под ключ на 1С-Битрикс, Shop-Script, Shopify: каталог, оплата, доставка, аналитика, SEO. 15 лет в e-commerce, магазины Tefal, Moulinex, Nintendo. Стоимость 99 000 ₽.",
         "h1": "Создание интернет-магазина под ключ",
         "intro": "Собираю магазины, которые продают, а не просто красиво выглядят. Структура каталога, карточка товара и оформление заказа проектируются через воронку продаж — так же, как я делал это для официальных магазинов международных брендов.",
         "includes": ["Структура каталога и навигация", "Карточки товаров, корзина, оформление заказа", "Подключение оплаты и служб доставки", "Адаптив под смартфоны", "Яндекс Метрика и GA4 с электронной торговлей", "Базовая SEO-оптимизация", "Обучение работе с магазином"],
         "packages": [("Под ключ", 99000, "", "Каталог, карточки, корзина, оформление заказа, оплата, доставка, адаптив, аналитика, базовое SEO, обучение")],
         "faq": [("На какой платформе лучше сделать интернет-магазин?", "Для магазина с интеграцией с 1С и большим каталогом подходит 1С-Битрикс. Shop-Script — быстрый и недорогой в поддержке вариант для среднего бизнеса. Для продаж за рубеж — Shopify. Работаю и с другими платформами — помогу выбрать под задачу и бюджет."), ("Сколько стоит создание интернет-магазина?", "Создание интернет-магазина под ключ — 99 000 ₽."), ("Сколько времени занимает разработка?", "От 7 до 21 рабочего дня в зависимости от объёма.")]},
  "en": {"name": "E-commerce store development",
         "short": "A store on 1C-Bitrix, Shop-Script, Shopify or other platforms, built around the sales funnel: catalogue, cart, payments, shipping and analytics.",
         "title": "E-commerce Store Development on 1C-Bitrix, Shop-Script, Shopify | Kuznetsov Ecommerce Studio",
         "desc": "Turnkey online store development: catalogue, payments, shipping, analytics and SEO. 15+ years in e-commerce for Tefal, Moulinex, Nintendo.",
         "h1": "Turnkey e-commerce store development",
         "intro": "I build stores that sell, not just look nice. Catalogue, product pages and checkout are designed around the sales funnel, the same way I did it for official stores of global brands.",
         "includes": ["Catalogue structure and navigation", "Product pages, cart and checkout", "Payment and shipping integrations", "Mobile-first layout", "GA4 with e-commerce tracking", "Basic SEO", "Handover and training"],
         "packages": [("Turnkey", 99000, "", "Catalogue, product pages, cart, checkout, payments, shipping, mobile, analytics, basic SEO, training")],
         "faq": [("Which platform should I choose?", "1C-Bitrix for large catalogues with 1C integration, Shop-Script for mid-size stores, Shopify for international sales. Other platforms on request."), ("How long does it take?", "From 7 to 21 working days depending on scope.")]}},

 {"slug": "nastrojka-google-analytics-4", "en_slug": "ga4-setup", "price": 20000, "show_price": True,
  "ru": {"name": "Настройка Google Analytics 4",
         "short": "GA4 с электронной торговлей и дашбордом: видно, откуда приходят покупатели, что смотрят и на каком шаге уходят.",
         "title": "Настройка Google Analytics 4 для интернет-магазина — 20 000 ₽",
         "desc": "Настройка GA4 для интернет-магазина: электронная торговля через Google Tag Manager, конверсии, дашборд в Looker Studio. Сертификат Google Analytics. 20 000 ₽.",
         "h1": "Настройка Google Analytics 4 для интернет-магазина",
         "intro": "Настрою GA4 так, чтобы вы видели всю воронку продаж: от источника трафика до покупки и выручки. Есть официальный профессиональный сертификат Google Analytics.",
         "includes": ["Установка GA4 через Google Tag Manager", "События электронной торговли: просмотр товара, корзина, оформление, покупка, выручка", "Настройка конверсий и ключевых событий", "Связка с Google Ads и Search Console", "Дашборд в Looker Studio", "Инструкция для самостоятельной работы"],
         "packages": [("Под ключ", 20000, "", "GA4 с электронной торговлей, конверсии и дашборд в Looker Studio")],
         "faq": [("Что такое электронная торговля в GA4?", "Это события, которые передают в аналитику просмотры товаров, добавления в корзину, оформления и покупки с суммой заказа. Без них не видно, на каком шаге теряются продажи.")]},
  "en": {"name": "Google Analytics 4 setup",
         "short": "GA4 with e-commerce tracking and a dashboard: see where buyers come from, what they view and where they drop off.",
         "title": "Google Analytics 4 E-commerce Setup | Kuznetsov Ecommerce Studio",
         "desc": "GA4 setup for online stores: e-commerce events via GTM, conversions and a Looker Studio dashboard. Google Analytics certified.",
         "h1": "Google Analytics 4 setup for online stores",
         "intro": "I set up GA4 so you can see the whole sales funnel, from traffic source to purchase and revenue. Official Google Analytics professional certificate.",
         "includes": ["GA4 via Google Tag Manager", "E-commerce events: view, cart, checkout, purchase, revenue", "Conversions and key events", "Google Ads and Search Console links", "Looker Studio dashboard", "Self-service guide"],
         "packages": [("Turnkey", 20000, "", "GA4 with e-commerce, conversions and a Looker Studio dashboard")],
         "faq": []}},

 {"slug": "nastrojka-yandex-metriki", "en_slug": "yandex-metrica-setup", "price": 20000, "show_price": True,
  "ru": {"name": "Настройка Яндекс Метрики",
         "short": "Метрика с целями, электронной коммерцией и вебвизором: видно, откуда приходят покупатели и где они уходят.",
         "title": "Настройка Яндекс Метрики для интернет-магазина — 20 000 ₽",
         "desc": "Настройка Яндекс Метрики для интернет-магазина: цели, электронная коммерция, вебвизор, карты кликов, отчёты. 20 000 ₽.",
         "h1": "Настройка Яндекс Метрики для интернет-магазина",
         "intro": "Настрою Метрику так, чтобы было видно, откуда приходят покупатели, как ведут себя на сайте и на каком шаге уходят.",
         "includes": ["Установка счётчика и проверка корректности данных", "Цели и конверсии", "Электронная коммерция: просмотры, корзина, покупки, выручка", "Вебвизор, карты кликов и скроллинга", "Связка с Яндекс Директом", "Отчёты и сегменты под ваш магазин"],
         "packages": [("Под ключ", 20000, "", "Метрика с целями, электронной коммерцией, вебвизором и отчётами")],
         "faq": [("Зачем нужна электронная коммерция в Метрике?", "Она передаёт в Метрику товары, корзины и заказы с суммой. Так видно, какие источники трафика и страницы приносят выручку, а не только посещения.")]},
  "en": {"name": "Yandex Metrica setup",
         "short": "Yandex Metrica with goals, e-commerce and Webvisor: see where buyers come from and where they leave.",
         "title": "Yandex Metrica Setup for Online Stores | Kuznetsov Ecommerce Studio",
         "desc": "Yandex Metrica setup for online stores: goals, e-commerce, Webvisor, click maps and reports.",
         "h1": "Yandex Metrica setup for online stores",
         "intro": "I set up Yandex Metrica so you can see where buyers come from, how they behave and where they drop off.",
         "includes": ["Counter install and data check", "Goals and conversions", "E-commerce: views, cart, purchases, revenue", "Webvisor, click and scroll maps", "Yandex Direct link", "Reports and segments"],
         "packages": [("Turnkey", 20000, "", "Metrica with goals, e-commerce, Webvisor and reports")],
         "faq": []}},

 {"slug": "tz-na-internet-magazin", "en_slug": "ecommerce-specification", "price": 20000, "show_price": True,
  "ru": {"name": "ТЗ на интернет-магазин и маркетплейс",
         "short": "Техническое задание, по которому разработчики делают без переделок: сценарии, функционал, интеграции, приёмка.",
         "title": "Техническое задание на интернет-магазин и маркетплейс — 20 000 ₽",
         "desc": "ТЗ на разработку интернет-магазина или маркетплейса: пользовательские сценарии, функционал, интеграции, критерии приёмки. Опыт создания маркетплейса с нуля. 20 000 ₽.",
         "h1": "Техническое задание на интернет-магазин и маркетплейс",
         "intro": "Хорошее ТЗ экономит бюджет на переделках. Пишу так, чтобы разработчик понял задачу без созвонов, а вы могли принять работу по чётким критериям. Сейчас строю маркетплейс с нуля для суперприложения Namba One.",
         "includes": ["Цели и пользовательские сценарии", "Структура и функционал", "Интеграции и данные", "Требования к аналитике", "Критерии приёмки", "Прототипы ключевых экранов"],
         "packages": [("Под ключ", 20000, "", "ТЗ на интернет-магазин или маркетплейс: сценарии, функционал, интеграции, аналитика, критерии приёмки")],
         "faq": []},
  "en": {"name": "Product specs for stores & marketplaces",
         "short": "Specs developers can build from without rework: user flows, features, integrations, acceptance criteria.",
         "title": "E-commerce & Marketplace Product Requirements (PRD) | Vadim Kuznetsov",
         "desc": "Product requirements for online stores and marketplaces: user flows, features, integrations and acceptance criteria.",
         "h1": "Product specifications for e-commerce and marketplaces",
         "intro": "A clear spec saves budget on rework. I'm currently building a marketplace from scratch for the Namba One super app.",
         "includes": ["Goals and user flows", "Features", "Integrations and data", "Analytics requirements", "Acceptance criteria"],
         "packages": [("Turnkey", 20000, "", "Spec for a store or marketplace: flows, features, integrations, analytics, acceptance criteria")],
         "faq": []}}

]

# Портфолио: заполнить описания и положить скриншоты в /img/portfolio/<id>.webp
PORTFOLIO = [
 {"id": "namba-one", "ru": ("Namba One", "Маркетплейс с нуля в мобильном суперприложении", "Строю маркетплейс внутри первого суперприложения Центральной Азии."), "en": ("Namba One", "Marketplace from scratch in a super app", "Building a marketplace inside Central Asia's first super app.")},
 {"id": "tefal", "ru": ("Tefal", "Официальный интернет-магазин", "Project / Product Manager: запуск и развитие магазина."), "en": ("Tefal", "Official online store", "Project / Product Manager: launch and growth.")},
 {"id": "moulinex", "ru": ("Moulinex", "Официальный интернет-магазин", "Руководил развитием продукта."), "en": ("Moulinex", "Official online store", "Led product development.")},
 {"id": "nestle-purina", "ru": ("Nestlé Purina", "Официальный интернет-магазин", "Project / Product Manager."), "en": ("Nestlé Purina", "Official online store", "Project / Product Manager.")},
 {"id": "nintendo", "ru": ("Nintendo", "Официальный интернет-магазин", "Project / Product Manager."), "en": ("Nintendo", "Official online store", "Project / Product Manager.")},
 {"id": "hansgrohe", "ru": ("Hansgrohe", "Официальный интернет-магазин", "Project / Product Manager."), "en": ("Hansgrohe", "Official online store", "Project / Product Manager.")},
 {"id": "mavi", "ru": ("Mavi", "Официальный интернет-магазин", "Project / Product Manager."), "en": ("Mavi", "Official online store", "Project / Product Manager.")},
 {"id": "alpika", "ru": ("Alpika", "Официальный интернет-магазин", "Project / Product Manager."), "en": ("Alpika", "Official online store", "Project / Product Manager.")},
 {"id": "akvatoriya", "ru": ("Акватория", "Интернет-магазин дистрибьютора сантехники, Казахстан", "Магазин одного из ведущих дистрибьюторов сантехники в Казахстане."), "en": ("Aquatoria", "Plumbing distributor store, Kazakhstan", "Store of a leading plumbing distributor in Kazakhstan.")},
]
