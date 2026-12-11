# -*- coding: utf-8 -*-
"""Static site generator for liranraz.co.il. Run: python3 build.py [--prod]"""
import os, re, json, html, shutil, sys, pathlib, datetime, urllib.parse
from content import SRC, PHONE, PHONE_TEL, EMAIL, ADDRESS_HE, ADDRESS_EN, PUBS, PUBLIC_REPORTS, EXPERTISE, CATS
from pages_he import HE
from pages_en import EN
from media_items import MEDIA
import articles as ART

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
PROD = "--prod" in sys.argv
DOMAIN = "https://liranraz.co.il"
TODAY = "2026-12-11"
FORM_ENDPOINT = "https://formsubmit.co/ajax/475b3f586f0f0b23b7e3ad938a823eb4"
FORM_ACTION = "https://formsubmit.co/475b3f586f0f0b23b7e3ad938a823eb4"
VER = "20261211c"

E = lambda s: html.escape(str(s), quote=True)
PERSON_ID = DOMAIN + "/#person"
ORG_ID = DOMAIN + "/#razore"
SITE_ID = DOMAIN + "/#website"

PAGES = []  # (path, lang) for sitemap


def canon(path):
    return DOMAIN + "/" + urllib.parse.quote(path.lstrip("/"), safe="/")


def relprefix(path):
    depth = path.strip("/").count("/") + (1 if path.strip("/") and not path.endswith(".html") else 0)
    if path.endswith(".html"):
        depth = path.strip("/").count("/")
    return "../" * depth if depth else "./"


def relink(doc, path):
    pre = relprefix(path)

    def rep(m):
        attr, target = m.group(1), m.group(2)
        t = target[1:]
        if t == "" or t.startswith("#"):
            return f'{attr}="{pre}{t}"' if pre != "./" else f'{attr}="./{t}"'
        return f'{attr}="{pre}{t}"'
    doc = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="' + re.sub(r'(^|,\s*)/(?!/)', lambda n: n.group(1) + pre, m.group(1)) + '"', doc)
    return re.sub(r'(href|src)="(/(?!/)[^"]*)"', rep, doc)


# --------------------------------------------------------------------------- icons
ICONS = {
    "field": '<path d="M12 3c-5 0-8 4-8 9s3 9 8 9 8-4 8-9-3-9-8-9Z" opacity=".35"/><path d="M12 7c-2.6 0-4 2.2-4 5s1.4 5 4 5 4-2.2 4-5-1.4-5-4-5Z"/><path d="M12 1v22"/>',
    "wave": '<path d="M2 12h2l2-6 3 12 3-15 3 18 3-12 2 3h2"/>',
    "leaf": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19 13 11"/>',
    "bars": '<path d="M4 20V14M9 20V10M14 20V6M19 20V3"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "drop": '<path d="M12 3s7 7.5 7 12a7 7 0 0 1-14 0c0-4.5 7-12 7-12Z"/>',
    "survey": '<path d="M9 4h6l1 2h3v15H5V6h3Z"/><path d="M9 12l2 2 4-4"/>',
    "tower": '<path d="M12 2 7 22M12 2l5 20M8.5 15h7M9.8 9h4.4M5 6h14"/>',
    "scale": '<path d="M12 3v18M5 21h14M4 7h16M7 7l-3 7a3 3 0 0 0 6 0Zm10 0-3 7a3 3 0 0 0 6 0Z"/>',
    "book": '<path d="M4 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4ZM20 4h-6a3 3 0 0 0-3 3"/><path d="M20 4v14h-7"/>',
    "mic": '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "phone": '<path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2Z"/>',
    "pin": '<path d="M12 22s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12Z"/><circle cx="12" cy="10" r="2.5"/>',
    "arrow": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    "ext": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "play": '<path d="M8 5v14l11-7Z"/>',
    "doc": '<path d="M6 2h9l5 5v15H6Z"/><path d="M14 2v6h6M9 13h8M9 17h6"/>',
}


def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'


# --------------------------------------------------------------------------- layout
NAV_HE = [("/about/", "על ד״ר רז"), ("/expertise/", "תחומי מומחיות"), ("/expert-witness/", "חוות דעת מומחה"),
          ("/research/", "מחקר"), ("/articles/", "מאמרים"), ("/media/", "בתקשורת"), ("/contact/", "צור קשר")]
NAV_EN = [("/en/about/", "About"), ("/en/expertise/", "Expertise"), ("/en/expert-witness/", "Expert witness"),
          ("/en/research/", "Research"), ("/en/media/", "Media"), ("/en/contact/", "Contact")]


def header(lang, path, alt):
    nav = NAV_HE if lang == "he" else NAV_EN
    items = []
    for href, label in nav:
        cur = ' aria-current="page"' if path.startswith(href) else ''
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    if lang == "he":
        sw = f'<a class="lang" href="{alt or "/en/"}" hreflang="en" lang="en">English</a>'
        brand = '<span class="brand-name">ד״ר לירן רז</span><span class="brand-sub">מדעי הסביבה · קרינה · אקוסטיקה · קיימות</span>'
        home, menu, skip = "/", "תפריט", "דילוג לתוכן"
    else:
        sw = f'<a class="lang" href="{alt or "/"}" hreflang="he" lang="he">עברית</a>'
        brand = '<span class="brand-name">Dr. Liran Raz</span><span class="brand-sub">Environmental science · EMF · Acoustics</span>'
        home, menu, skip = "/en/", "Menu", "Skip to content"
    return f'''<a class="skip" href="#main">{skip}</a>
<header class="site-header">
 <div class="wrap hdr">
  <a class="brand" href="{home}">{brand}</a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">{menu}</button>
  <nav id="site-nav" class="site-nav" aria-label="{'ראשי' if lang == 'he' else 'Main'}">
   <ul>{''.join(items)}</ul>{sw}
  </nav>
 </div>
</header>'''


def footer(lang):
    y = "2026"
    if lang == "he":
        return f'''<footer class="site-footer">
 <div class="wrap ft">
  <div>
   <p class="ft-name">ד״ר לירן רז</p>
   <p>מנכ״ל <a href="{SRC['razore']}" rel="noopener">רזאור הנדסה וייעוץ בע״מ</a> ו<a href="{SRC['vital']}" rel="noopener">קבוצת ויטל הררי</a></p>
   <address>{ADDRESS_HE}<br>טלפון: <a href="tel:{PHONE_TEL}" dir="ltr">{PHONE}</a><br>דוא״ל: <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></address>
  </div>
  <div>
   <p class="ft-h">באתר</p>
   <ul><li><a href="/expertise/">תחומי מומחיות</a></li><li><a href="/expert-witness/">חוות דעת מומחה</a></li><li><a href="/research/">מחקר ופרסומים</a></li><li><a href="/articles/">מאמרים</a></li><li><a href="/media/">בתקשורת ובהרצאות</a></li><li><a href="/sitemap/">מפת אתר</a></li></ul>
  </div>
  <div>
   <p class="ft-h">מידע משפטי</p>
   <ul><li><a href="/accessibility/">הצהרת נגישות</a></li><li><a href="/privacy/">מדיניות פרטיות</a></li><li><a href="/terms/">תנאי שימוש</a></li><li><a href="/en/" lang="en">English</a></li></ul>
  </div>
 </div>
 <div class="wrap ft-bottom"><p>© {y} רזאור הנדסה וייעוץ בע״מ. האתר אינו משתמש בעוגיות ובכלי מעקב.</p></div>
</footer>'''
    return f'''<footer class="site-footer">
 <div class="wrap ft">
  <div>
   <p class="ft-name">Dr. Liran Raz</p>
   <p>CEO, <a href="{SRC['razore']}" rel="noopener">Razore Engineering &amp; Consulting Ltd.</a> and the <a href="{SRC['vital']}" rel="noopener">Vital-Harari group</a></p>
   <address>{ADDRESS_EN}<br>Phone: <a href="tel:{PHONE_TEL}">+972-3-6022210</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></address>
  </div>
  <div>
   <p class="ft-h">Site</p>
   <ul><li><a href="/en/expertise/">Expertise</a></li><li><a href="/en/expert-witness/">Expert witness</a></li><li><a href="/en/research/">Research</a></li><li><a href="/en/media/">Media</a></li><li><a href="/articles/" hreflang="he">Articles (Hebrew)</a></li></ul>
  </div>
  <div>
   <p class="ft-h">Legal</p>
   <ul><li><a href="/en/accessibility/">Accessibility</a></li><li><a href="/en/privacy/">Privacy</a></li><li><a href="/en/terms/">Terms</a></li><li><a href="/" lang="he" hreflang="he">עברית</a></li></ul>
  </div>
 </div>
 <div class="wrap ft-bottom"><p>© {y} Razore Engineering &amp; Consulting Ltd. This site uses no cookies or trackers.</p></div>
</footer>'''


def person_ld(lang="he"):
    return {
        "@type": "Person", "@id": PERSON_ID,
        "name": "ד״ר לירן רז" if lang == "he" else "Dr. Liran Raz",
        "alternateName": ["Liran Shmuel Yair Raz Steinkrycer", "Liran Raz-Steinkrycer", "לירן רז שטיינקריצר", "Dr. Liran Raz"],
        "honorificPrefix": "Dr.",
        "jobTitle": "מנכ״ל רזאור הנדסה וייעוץ" if lang == "he" else "CEO, Razore Engineering & Consulting",
        "description": "ד״ר (2026) למדעי הטבע והסביבה, מומחה לקרינה בלתי מייננת, אקוסטיקה ובנייה בת קיימא" if lang == "he" else
        "Doctorate (2026) in natural and environmental sciences; expert in non-ionizing radiation (EMF/ELF), acoustics and sustainable building",
        "url": DOMAIN + ("/" if lang == "he" else "/en/"),
        "image": DOMAIN + "/assets/img/liran-410.webp",
        "worksFor": {"@id": ORG_ID},
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": "University of Haifa", "url": "https://www.haifa.ac.il/"},
                     {"@type": "CollegeOrUniversity", "name": "Ariel University"}],
        "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree",
                          "educationalLevel": "Doctorate",
                          "name": "ד״ר (2026), מדעי הטבע והסביבה" if lang == "he" else "Doctorate (2026), Natural and Environmental Sciences",
                          "dateCreated": "2026"},
        "knowsAbout": ["Non-ionizing radiation", "ELF magnetic fields", "RF exposure", "Acoustics", "Environmental noise",
                       "Green building SI 5281", "Energy rating SI 5282", "Microclimate", "Urban runoff", "Environmental impact assessment"],
        "sameAs": [SRC["orcid"], SRC["cris"], SRC["sciprofiles"], "https://www.scilit.com/scholars/20361965"],
        "identifier": {"@type": "PropertyValue", "propertyID": "ORCID", "value": "0000-0003-3894-1781"},
    }


def org_ld():
    return {"@type": "Organization", "@id": ORG_ID, "name": "רזאור הנדסה וייעוץ בע״מ", "alternateName": "Razore Engineering & Consulting Ltd.",
            "url": SRC["razore"], "telephone": "+972-3-6022210", "email": EMAIL,
            "address": {"@type": "PostalAddress", "streetAddress": "ז׳בוטינסקי 61, ב.ס.ר סיטי C, קומה 23", "addressLocality": "פתח תקווה", "addressCountry": "IL"},
            "founder": {"@id": PERSON_ID}}


def page(path, lang, title, desc, body, alt=None, ld=None, crumbs=None, og_type="website", extra_head="", noindex=False, body_cls=""):
    """path: site path like '/about/' ; alt: path of alternate-language page"""
    body = re.sub(r'(?<![\w"/=-])(3000-0[12]-[45]|10\.3390/su\d+)(?![\w"])', r'<span class="ltr nw">\1</span>', body)
    t_full = title if ("לירן רז" in title or "Liran Raz" in title) else (f"{title} | ד״ר לירן רז" if lang == "he" else f"{title} | Dr. Liran Raz")
    dirn = "rtl" if lang == "he" else "ltr"
    hre = ""
    if alt:
        he_p, en_p = (path, alt) if lang == "he" else (alt, path)
        hre = f'<link rel="alternate" hreflang="he" href="{canon(he_p)}">\n<link rel="alternate" hreflang="en" href="{canon(en_p)}">\n<link rel="alternate" hreflang="x-default" href="{canon(he_p)}">\n'
    graph = [{"@type": "WebSite", "@id": SITE_ID, "url": DOMAIN + "/", "name": "ד״ר לירן רז", "inLanguage": ["he", "en"], "publisher": {"@id": PERSON_ID}}]
    if ld:
        graph += ld if isinstance(ld, list) else [ld]
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": canon(p)} for i, (p, n) in enumerate(crumbs)]})
    ldj = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    robots = '<meta name="robots" content="noindex, nofollow">' if (noindex or not PROD) else '<meta name="robots" content="index, follow, max-image-preview:large">'
    bc = ""
    if crumbs and len(crumbs) > 1:
        lis = "".join(f'<li><a href="{p}">{E(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{E(n)}</li>' for i, (p, n) in enumerate(crumbs))
        bc = f'<nav class="crumbs wrap" aria-label="{"פירורי לחם" if lang == "he" else "Breadcrumb"}"><ol>{lis}</ol></nav>'
    doc = f'''<!doctype html>
<html lang="{lang}" dir="{dirn}" class="no-js">
<head>
<meta charset="utf-8">
{'@@BASE@@' + chr(10) if path == "/404.html" else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src https://formsubmit.co; form-action https://formsubmit.co; base-uri 'self'; object-src 'none'; frame-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{E(t_full)}</title>
<meta name="description" content="{E(desc)}">
{robots}
<link rel="canonical" href="{canon(path)}">
{hre}<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{E(t_full)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon(path)}">
<meta property="og:image" content="{DOMAIN}/assets/img/og.png">
<meta property="og:locale" content="{'he_IL' if lang == 'he' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A1628">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/heebo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/frl.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={VER}">
<noscript><link rel="stylesheet" href="/assets/css/nojs.css?v={VER}"></noscript>
<link rel="alternate" type="application/rss+xml" title="מאמרים, ד״ר לירן רז" href="/feed.xml">
{extra_head}<script type="application/ld+json">{ldj}</script>
</head>
<body class="{body_cls}">
{header(lang, path, alt)}
{bc}
<main id="main" tabindex="-1">
{body}
</main>
{footer(lang)}
<script src="/assets/js/site.js?v={VER}" defer></script>
</body>
</html>
'''
    doc = relink(doc, path)
    doc = doc.replace('@@BASE@@', '<base href="' + ('/' if PROD else '/liranraz-site/') + '">')
    write(path, doc)
    if not noindex:
        PAGES.append((path, lang, alt))


def write(path, doc):
    p = path.lstrip("/")
    if not p.endswith(".html") and not p.endswith(".xml") and not p.endswith(".txt"):
        p = (p + "/index.html") if p else "index.html"
    f = OUT / p
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, encoding="utf-8")


def redirect_stub(old_path, new_path, title="הדף הועבר"):
    """Static redirect for legacy URLs: meta refresh + canonical + visible link."""
    tgt_abs = canon(new_path)
    doc = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; base-uri 'self'; object-src 'none'">
<title>{E(title)} | ד״ר לירן רז</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{tgt_abs}">
<meta http-equiv="refresh" content="0; url={relprefix(old_path) + new_path.lstrip("/")}">
<link rel="stylesheet" href="/assets/css/site.css?v={VER}">
<noscript><link rel="stylesheet" href="/assets/css/nojs.css?v={VER}"></noscript>
</head>
<body class="stub">
<main id="main" class="wrap narrow section">
<h1>הדף עבר לכתובת חדשה</h1>
<p>אם המעבר לא קרה מעצמו, <a href="{new_path}">המשיכו לדף החדש</a>.</p>
<p lang="en" dir="ltr">This page has moved. <a href="{new_path}">Continue to the new page</a>.</p>
</main>
</body>
</html>
'''
    write(old_path, relink(doc, old_path))


# --------------------------------------------------------------------------- shared fragments
def field_svg(cls="field"):
    return f'<img class="{cls}" src="/assets/img/field.svg" alt="" width="1200" height="800" decoding="async">'


def cards_expertise(lang="he"):
    o = []
    for x in EXPERTISE:
        if lang == "he":
            o.append(f'<li class="card ex"><a href="/expertise/{x["slug"]}/">{icon(x["icon"], "ic lg")}<h3>{E(x["he_name"])}</h3><p>{E(x["he_short"])}</p></a></li>')
        else:
            o.append(f'<li class="card ex"><a href="/en/expertise/#{x["slug"]}">{icon(x["icon"], "ic lg")}<h3>{E(x["en_name"])}</h3><p>{E(x["en_short"])}</p></a></li>')
    return '<ul class="grid g4" role="list">' + ''.join(o) + '</ul>'


def pub_list(lang="he", short=False):
    o = []
    for p in PUBS:
        if lang == "he":
            summ = "" if short else f'<p>{E(p["he"])}</p>'
            o.append(f'''<li class="pub"><p class="pub-meta"><span>{p["journal"]} {p["cite"]}</span> · <span>{p["year"]}</span></p>
<h3 lang="en" dir="ltr">{E(p["title"])}</h3><p class="pub-he">{E(p["he_title"])}</p>{summ}
<p class="pub-authors" lang="en" dir="ltr">{E(p["authors"])}</p>
<p class="pub-links"><a href="{p["url"]}" rel="noopener">לקריאת המאמר המלא (גישה פתוחה)</a> · <a href="https://doi.org/{p["doi"]}" rel="noopener" dir="ltr">doi:{p["doi"]}</a></p></li>''')
        else:
            summ = "" if short else f'<p>{E(p["en"])}</p>'
            o.append(f'''<li class="pub"><p class="pub-meta"><span>{p["journal"]} {p["cite"]}</span> · <span>{p["year"]}</span></p>
<h3>{E(p["title"])}</h3>{summ}<p class="pub-authors">{E(p["authors"])}</p>
<p class="pub-links"><a href="{p["url"]}" rel="noopener">Read the open-access paper</a> · <a href="https://doi.org/{p["doi"]}" rel="noopener">doi:{p["doi"]}</a></p></li>''')
    return '<ol class="pubs" role="list">' + ''.join(o) + '</ol>'


def pub_ld():
    out = []
    for p in PUBS:
        out.append({"@type": "ScholarlyArticle", "headline": p["title"], "datePublished": p["date"],
                    "author": [{"@id": PERSON_ID}] + [{"@type": "Person", "name": n.strip()} for n in p["authors"].split(",")[1:]],
                    "isPartOf": {"@type": "Periodical", "name": "Sustainability", "issn": "2071-1050"},
                    "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]},
                    "url": p["url"], "isAccessibleForFree": True, "inLanguage": "en"})
    return out


def article_card(a):
    return f'''<li class="card art"><a href="/articles/{a["slug"]}/"><p class="tag">{E(CATS[a["cat"]][0])}</p><h3>{E(a["title"])}</h3><p>{E(a["desc"])}</p><p class="meta">{a["minutes"]} דקות קריאה</p></a></li>'''


def contact_form(lang="he"):
    if lang == "he":
        L = dict(name="שם מלא", email="דוא״ל", phone="טלפון (לא חובה)", topic="נושא הפנייה", msg="תוכן הפנייה",
                 consent=f'קראתי את <a href="/privacy/">מדיניות הפרטיות</a> ואני מסכים/ה שהפרטים שמסרתי ישמשו למענה על פנייתי.',
                 send="שליחה", req="שדה חובה", opts=["חוות דעת מומחה", "קרינה בלתי מייננת", "אקוסטיקה ורעש", "בנייה ירוקה ודירוג אנרגטי",
                                                     "מיקרו־אקלים, נגר וסביבה", "הרצאה או ראיון", "מחקר ושיתוף פעולה", "אחר"],
                 subj="פנייה חדשה מהאתר liranraz.co.il", note="השדות המסומנים בכוכבית הם שדות חובה. הטופס נשלח בחיבור מוצפן לשירות FormSubmit, ומשם בדוא״ל למשרד.",
                 ok="הפנייה נשלחה. נחזור אליכם בהקדם.", err="השליחה נכשלה. אפשר לכתוב ישירות אל info@razore.co.il או להתקשר 03-6022210.")
    else:
        L = dict(name="Full name", email="Email", phone="Phone (optional)", topic="Topic", msg="Message",
                 consent='I have read the <a href="/en/privacy/">privacy policy</a> and agree that my details will be used to answer my enquiry.',
                 send="Send", req="required", opts=["Expert opinion / testimony", "EMF and non-ionizing radiation", "Acoustics and noise",
                                                    "Green building and energy", "Infrastructure consulting", "Lecture or interview", "Research collaboration", "Other"],
                 subj="New enquiry from liranraz.co.il (EN)", note="Fields marked with an asterisk are required. The form is sent over an encrypted connection to the FormSubmit service and then by email to our office.",
                 ok="Thank you, your message was sent. We will reply soon.", err="Sending failed. Please write to info@razore.co.il or call +972-3-6022210.")
    opts = ''.join(f'<option>{E(o)}</option>' for o in L["opts"])
    return f'''<form class="cform" id="contact-form" action="{FORM_ACTION}" method="POST" data-endpoint="{FORM_ENDPOINT}" data-ok="{E(L['ok'])}" data-err="{E(L['err'])}" novalidate>
<input type="hidden" name="_subject" value="{E(L['subj'])}">
<input type="hidden" name="_cc" value="{EMAIL}">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<div class="hp" aria-hidden="true"><label for="f-honey">Leave empty</label><input type="text" id="f-honey" name="_honey" tabindex="-1" autocomplete="off"></div>
<p class="fnote">{L['note']}</p>
<div class="frow"><label for="f-name">{L['name']} <span aria-hidden="true">*</span></label><input id="f-name" name="name" type="text" autocomplete="name" required aria-required="true" aria-describedby="e-name"><p class="ferr" id="e-name" hidden>{L['req']}</p></div>
<div class="frow two"><div><label for="f-email">{L['email']} <span aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" dir="ltr" required aria-required="true" aria-describedby="e-email"><p class="ferr" id="e-email" hidden>{L['req']}</p></div>
<div><label for="f-phone">{L['phone']}</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" dir="ltr"></div></div>
<div class="frow"><label for="f-topic">{L['topic']}</label><select id="f-topic" name="topic">{opts}</select></div>
<div class="frow"><label for="f-msg">{L['msg']} <span aria-hidden="true">*</span></label><textarea id="f-msg" name="message" rows="6" required aria-required="true" aria-describedby="e-msg"></textarea><p class="ferr" id="e-msg" hidden>{L['req']}</p></div>
<div class="frow check"><input id="f-consent" name="privacy_consent" type="checkbox" value="yes" required aria-required="true" aria-describedby="e-consent"><label for="f-consent">{L['consent']} <span aria-hidden="true">*</span></label><p class="ferr" id="e-consent" hidden>{L['req']}</p></div>
<button class="btn primary" type="submit">{L['send']}</button>
<p class="fstatus" role="status" aria-live="polite"></p>
</form>'''


# --------------------------------------------------------------------------- build
def build():
    if OUT.exists():
        for item in OUT.iterdir():
            if item.name == "assets":
                for sub in item.iterdir():
                    if sub.name in ("css", "js"):
                        shutil.rmtree(sub)
                continue
            if item.name == ".git":
                continue
            shutil.rmtree(item) if item.is_dir() else item.unlink()
    OUT.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "build/static/css", OUT / "assets/css")
    shutil.copytree(ROOT / "build/static/js", OUT / "assets/js")
    for f in (ROOT / "build/static/img").iterdir():
        (OUT / "assets/img").mkdir(parents=True, exist_ok=True)
        shutil.copy(f, OUT / "assets/img" / f.name)
    arts = ART.load_all()
    ctx = dict(page=page, E=E, icon=icon, field_svg=field_svg, cards_expertise=cards_expertise, pub_list=pub_list,
               pub_ld=pub_ld, article_card=article_card, contact_form=contact_form, person_ld=person_ld, org_ld=org_ld,
               SRC=SRC, PHONE=PHONE, PHONE_TEL=PHONE_TEL, EMAIL=EMAIL, ADDRESS_HE=ADDRESS_HE, ADDRESS_EN=ADDRESS_EN,
               PUBS=PUBS, PUBLIC_REPORTS=PUBLIC_REPORTS, EXPERTISE=EXPERTISE, CATS=CATS, MEDIA=MEDIA, arts=arts,
               canon=canon, PERSON_ID=PERSON_ID, ORG_ID=ORG_ID, DOMAIN=DOMAIN, TODAY=TODAY, redirect_stub=redirect_stub,
               write=write, relink=relink, PAGES=PAGES)
    HE(ctx)
    EN(ctx)
    legacy(ctx)
    seo_files(arts)
    shutil.copy(OUT / "assets/img/favicon.ico", OUT / "favicon.ico")
    (OUT / ".nojekyll").write_text("")
    if PROD:
        (OUT / "CNAME").write_text("liranraz.co.il\n")
    print("pages:", len(PAGES), "articles:", len(arts))


LEGACY = {
    # old path -> new path (real content pages at old Hebrew slugs are generated in pages_he)
    "/about-us/": "/about/", "/about-us/feed/": "/about/", "/profile/": "/about/", "/profil/": "/about/", "/הצוות/": "/about/",
    "/צור-קשר/": "/contact/", "/contact/feed/": "/contact/", "/כיצד-מגיעים/": "/contact/",
    "/מאמרים/": "/articles/", "/news/": "/articles/", "/hello-world/": "/articles/", "/hello-world/feed/": "/articles/",
    "/category/categories/": "/articles/", "/category/categories/feed/": "/articles/",
    "/site-map/": "/sitemap/", "/site-map/feed/": "/sitemap/", "/מפת-אתר/": "/sitemap/",
    "/שאלות-ותשובות/": "/מומחה-קרינה/", "/קרינה-פרטית/": "/expertise/radiation/",
    "/לקוחות-מדברים/": "/about/", "/דף-הבית/feed/": "/", "/ראשי-טיקר-טסט/": "/", "/ראשי-טיקר-טסט/צור-קשר/": "/contact/",
    "/גלאוקומה-בכלב-ובחתול/": "/", "/ניתוח_קטרקט_בכלב/": "/", "/פתרונות-מתקדמים-לכיבים-קשים-בקרנית/": "/",
    "/login/": "/", "/logout/": "/", "/lostpassword/": "/", "/wp-admin/": "/",
    "/feed/": "/articles/", "/comments/feed/": "/articles/",
}
# directory-less legacy URLs (2013 era) e.g. /about-us -> GitHub Pages adds the slash automatically when the folder exists.
QUERY_MAP = {"1": "/articles/", "47": "/contact/", "435": "/", "621": "/תאימות-אלקטרומגנטית/", "1282": "/expertise/radiation/",
             "1526": "/", "1527": "/", "1799": "/", "1986": "/בדיקות-קרינה/", "2168": "/מדידות-קרינה/", "2172": "/ייעוץ-קרינה/",
             "2176": "/המלצות-בריאות/", "2180": "/מומחה-קרינה/", "2213": "/about/"}


def legacy(ctx):
    for old, new in LEGACY.items():
        redirect_stub(old, new)
    # map for the client-side fallback (404 page and ?p= / ?page_id= on home)
    m = {urllib.parse.unquote(k).rstrip("/"): v for k, v in LEGACY.items()}
    for k in ["/מומחה-קרינה", "/מדידות-קרינה", "/בדיקות-קרינה", "/ייעוץ-קרינה", "/תאימות-אלקטרומגנטית", "/המלצות-בריאות"]:
        m[k] = k + "/"
    js = "/* legacy URL map, generated */\nwindow.LEGACY_MAP=" + json.dumps(m, ensure_ascii=False) + ";\nwindow.LEGACY_Q=" + json.dumps(QUERY_MAP, ensure_ascii=False) + ";\n"
    (OUT / "assets/js/legacy-map.js").write_text(js, encoding="utf-8")


def seo_files(arts):
    urls = []
    for path, lang, alt in PAGES:
        alts = ""
        if alt:
            he_p, en_p = (path, alt) if lang == "he" else (alt, path)
            alts = f'<xhtml:link rel="alternate" hreflang="he" href="{canon(he_p)}"/><xhtml:link rel="alternate" hreflang="en" href="{canon(en_p)}"/><xhtml:link rel="alternate" hreflang="x-default" href="{canon(he_p)}"/>'
        urls.append(f'<url><loc>{canon(path)}</loc><lastmod>{TODAY}</lastmod>{alts}</url>')
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n"
    (OUT / "sitemap.xml").write_text(sm, encoding="utf-8")
    if PROD:
        robots = f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n"
    else:
        robots = "# Preview build. The production build allows indexing.\nUser-agent: *\nDisallow: /\n"
    (OUT / "robots.txt").write_text(robots, encoding="utf-8")
    items = []
    for a in sorted(arts, key=lambda x: (x["date"], -x["order"]), reverse=True)[:40]:
        d = datetime.datetime.strptime(a["date"], "%Y-%m-%d").strftime("%a, %d %b %Y 08:00:00 +0200")
        items.append(f'<item><title>{E(a["title"])}</title><link>{canon("/articles/" + a["slug"] + "/")}</link><guid>{canon("/articles/" + a["slug"] + "/")}</guid><pubDate>{d}</pubDate><description>{E(a["desc"])}</description></item>')
    rss = f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>מאמרים, ד״ר לירן רז</title><link>{DOMAIN}/articles/</link><description>מאמרים מקצועיים בנושאי קרינה, אקוסטיקה, בנייה ירוקה וסביבה</description><language>he</language>\n' + "\n".join(items) + "\n</channel></rss>\n"
    for fn in ("feed.xml", "atom.xml", "index.xml", "feeds/all.atom.xml"):
        (OUT / fn).parent.mkdir(parents=True, exist_ok=True)
        (OUT / fn).write_text(rss, encoding="utf-8")
    idx = f'<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><sitemap><loc>{DOMAIN}/sitemap.xml</loc><lastmod>{TODAY}</lastmod></sitemap></sitemapindex>\n'
    for fn in ("sitemap-misc.xml", "sitemap-pt-page-2014-07.xml", "sitemap-pt-page-2017-04.xml", "sitemap-pt-post-2017-07.xml", "sitemap-pt-post-2018-11.xml", "sitemap_index.xml"):
        (OUT / fn).write_text(idx, encoding="utf-8")


if __name__ == "__main__":
    build()
