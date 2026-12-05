# Kuznetsov Ecommerce Studio — сайт kuznetsovecommerce.com (RU/EN)

## Что заменить перед запуском
1. `site_build/data.py`: FORM_ENDPOINT (форма; бесплатно через formspree.io), TELEGRAM, EMAIL, KWORK. Затем `python3 build.py`.
2. Скриншоты: положить в `img/portfolio/<id>.webp` (800×500): namba-one, tefal, moulinex, nestle-purina, nintendo, hansgrohe, mavi, alpika, akvatoriya. Описания проектов — в PORTFOLIO в data.py.
3. `img/og.jpg` (1200×630) — превью для соцсетей и мессенджеров.
4. Счётчики Яндекс Метрики и GA4 вставить в <head> (в build.py, функция page). Цель формы: `lead` / `generate_lead` уже отправляется.
5. Когда придёт семантика из Wordstat — уточню title, description, H1 и тексты под частотные фразы.

## Хостинг
Статика: Cloudflare Pages, Netlify, GitHub Pages или любой хостинг. Залить содержимое папки в корень, указать 404.html.

## После публикации
- Яндекс Вебмастер и Google Search Console: подтвердить сайт, отправить sitemap.xml.
- В Вебмастере указать регион и связать с Яндекс Бизнесом при желании.

## SEO уже сделано
Отдельная страница под каждую услугу (RU /uslugi/…, EN /en/services/…), уникальные title/description/H1, canonical, hreflang RU/EN/x-default, Open Graph, Schema.org (Person, ProfessionalService, Service+Offer, FAQPage, BreadcrumbList), sitemap.xml с hreflang, robots.txt, перелинковка между услугами, ЧПУ, lazy-load изображений, адаптив, без внешних шрифтов и библиотек.

## Деплой (Cloudflare Pages + GitHub)
- Сборка локально: `python3 src/build.py`; флаг NOINDEX в src/data.py.
- Framework preset: None. Build command: пусто. Build output directory: `public`.
- Каждый push в `main` автоматически публикует сайт.
- Исходники генератора в `src/`. Сейчас `public/` закрыт от индексации (robots.txt Disallow + meta noindex) до замены заглушек.
