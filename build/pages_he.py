# -*- coding: utf-8 -*-
"""Hebrew pages."""
import json
from media_items import MEDIA, PROFILES, PRESENTATIONS

MONTHS = ["ינואר", "פברואר", "מרץ", "אפריל", "מאי", "יוני", "יולי", "אוגוסט", "ספטמבר", "אוקטובר", "נובמבר", "דצמבר"]


def he_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} ב{MONTHS[int(m) - 1]} {y}"


def HE(c):
    page, E, icon, SRC = c["page"], c["E"], c["icon"], c["SRC"]
    arts, EXP, CATS = c["arts"], c["EXPERTISE"], c["CATS"]
    PERSON_ID, DOMAIN, canon = c["PERSON_ID"], c["DOMAIN"], c["canon"]
    legacy_js = '<script src="/assets/js/legacy-map.js" defer></script>\n'
    n_art = len(arts)

    def src(key, label):
        return f'<a href="{SRC[key]}" rel="noopener">{E(label)}</a>'

    def cta_block(title="רוצים להתייעץ על פרויקט?", text="אפשר לכתוב או להתקשר למשרד. נחזור אליכם עם שאלות ממוקדות והצעה לדרך עבודה."):
        return f'''<section class="section dark"><div class="wrap split">
<div><h2>{title}</h2><p class="lead">{text}</p></div>
<div><div class="cta"><a class="btn primary" href="/contact/">לטופס יצירת קשר</a><a class="btn ghost" href="tel:{c['PHONE_TEL']}">טלפון <span dir="ltr">{c['PHONE']}</span></a></div></div>
</div></section>'''

    def by_cat(cat, n=3, exclude=None):
        return [a for a in arts if a["cat"] == cat and a["slug"] != exclude][:n]

    # ------------------------------------------------------------------ HOME
    latest = [a for a in arts if a["series"] == "publish"][:6]
    media_teaser = "".join(
        f'<li class="card"><a href="/media/#m-{m["date"]}"><p class="tag">{E(m["outlet_he"])}</p><h3>{E(m["title_he"])}</h3><p class="meta">{E(m["date_he"])}</p></a></li>'
        for m in MEDIA[:3])
    body = f'''<section class="hero">{c["field_svg"]()}
<div class="wrap hero-in">
 <div>
  <p class="eyebrow">ד״ר למדעי הטבע והסביבה · מנכ״ל רזאור הנדסה וייעוץ וקבוצת ויטל הררי</p>
  <h1>ד״ר לירן רז</h1>
  <p class="lead">מדען סביבה ומהנדס שמלווה יזמים, רשויות ובתי משפט בשאלות של קרינה בלתי מייננת, רעש ואקוסטיקה, בנייה ירוקה ואיכות סביבה. המטרה פשוטה: שהפרויקט ייבנה, ושיהיה טוב לגור ולעבוד בו.</p>
  <div class="cta"><a class="btn primary" href="/contact/">ליצירת קשר</a><a class="btn ghost" href="/expertise/">תחומי המומחיות</a></div>
 </div>
 <figure class="portrait"><img src="/assets/img/liran-410.webp" srcset="/assets/img/liran-280.webp 280w, /assets/img/liran-410.webp 410w" sizes="(max-width: 820px) 300px, 380px" width="410" height="512" alt="ד״ר לירן רז" fetchpriority="high"></figure>
</div></section>
<section class="section"><div class="wrap">
<ul class="facts" role="list">
 <li><strong>ד״ר למדעי הטבע והסביבה</strong><span>מחקר הדוקטורט עסק בחשיפה לשדות מגנטיים בתדר נמוך (ELF)</span></li>
 <li><strong>היתרי מדידה ELF ו־RF</strong><span>מהמשרד להגנת הסביבה, מס׳ 3000-01-4 ו־3000-02-5</span></li>
 <li><strong>{len(c["PUBS"])} מאמרים בכתב עת שפיט</strong><span>Sustainability (MDPI), בשנים 2022 עד 2026</span></li>
 <li><strong>{n_art} מאמרים מקצועיים</strong><span>על קרינה, רעש, בנייה ירוקה, אנרגיה וסביבה</span></li>
</ul>
</div></section>
<section class="section alt"><div class="wrap split">
 <div>
  <p class="eyebrow">הגישה</p>
  <h2>ידע מדעי שהופך להחלטות בשטח</h2>
  <p>ד״ר לירן רז עובד שנים רבות בנקודת המפגש בין פיתוח לבין סביבה. הוא ייסד את רזאור הנדסה וייעוץ בתחילת שנות האלפיים, ומאז סייע ומסייע ליזמים רבים להוציא לפועל פרויקטים של מגורים, משרדים, מוסדות ציבור ותשתיות, תוך שמירה על הסביבה, על הבריאות ועל איכות החיים של מי שיגור ויעבוד בהם.</p>
  <p>לצד העבודה המקצועית הוא מלמד. הוא שימש מרצה ומדריך בכיר בקורס להכשרת מודדי קרינה מטעם המשרד להגנת הסביבה, פיתח תוכנית חינוכית לבתי ספר בשם ״חיים בשלום עם הטכנולוגיה״, ומרצה לממוני סביבה ובטיחות ולמהנדסים.</p>
  <p><a href="/about/">לסיפור המלא ולקורות החיים</a></p>
 </div>
 <div class="box note">
  <h3>מה מנחה את העבודה</h3>
  <ul class="checks">
   <li>מדידה לפי הנהלים, ודוח שאפשר לבדוק ולשחזר</li>
   <li>שפה ברורה ליזם, לוועדה ולשופט</li>
   <li>פתרון הנדסי שאפשר לבנות, לא רק רשימת דרישות</li>
   <li>רגולציה מעודכנת, עם מקור לכל טענה</li>
  </ul>
 </div>
</div></section>
<section class="section"><div class="wrap">
 <p class="eyebrow">תחומי מומחיות</p>
 <h2>שמונה תחומים, צוות אחד</h2>
 <p class="lead">ברזאור ובקבוצת ויטל הררי כל התחומים שנוגעים בהיתר הבנייה ובאכלוס יושבים תחת קורת גג אחת, כך שהיזם מקבל תמונה מלאה ולא שמונה דוחות שלא מדברים זה עם זה.</p>
 {c["cards_expertise"]("he")}
</div></section>
<section class="section alt"><div class="wrap">
 <p class="eyebrow">מחקר</p>
 <h2>פרסומים אחרונים</h2>
 {c["pub_list"]("he", short=True)}
 <p><a class="btn line" href="/research/">לכל המחקר והפרסומים</a></p>
</div></section>
<section class="section"><div class="wrap">
 <p class="eyebrow">מאמרים</p>
 <h2>מהבלוג המקצועי</h2>
 <ul class="grid g3" role="list">{"".join(c["article_card"](a) for a in latest)}</ul>
 <p class="center"><a class="btn line" href="/articles/">לכל {n_art} המאמרים</a></p>
</div></section>
<section class="section alt"><div class="wrap">
 <p class="eyebrow">בתקשורת</p>
 <h2>ראיונות וכתבות</h2>
 <ul class="grid g3" role="list">{media_teaser}</ul>
 <p><a href="/media/">לכל הפריטים בתקשורת ובהרצאות</a></p>
</div></section>
{cta_block()}'''
    ld = [c["person_ld"]("he"), c["org_ld"](),
          {"@type": "ProfilePage", "@id": DOMAIN + "/#profile", "url": DOMAIN + "/", "name": "ד״ר לירן רז", "inLanguage": "he",
           "mainEntity": {"@id": PERSON_ID}, "dateModified": c["TODAY"]}]
    page("/", "he", "ד״ר לירן רז | מדעי הסביבה, קרינה, אקוסטיקה ובנייה ירוקה",
         "ד״ר לירן רז, ד״ר למדעי הטבע והסביבה ומנכ״ל רזאור הנדסה וייעוץ: מומחה לקרינה בלתי מייננת, אקוסטיקה, בנייה ירוקה, דירוג אנרגטי וסקרים סביבתיים. חוות דעת מומחה, מחקר ומאמרים.",
         body, alt="/en/", ld=ld, og_type="profile", extra_head=legacy_js)

    # ------------------------------------------------------------------ ABOUT
    body = f'''<header class="phead"><div class="wrap split">
<div><p class="eyebrow">קורות חיים</p><h1>ד״ר לירן רז</h1>
<p class="lead">ד״ר למדעי הטבע והסביבה, מהנדס ויזם. מנכ״ל רזאור הנדסה וייעוץ בע״מ וקבוצת ויטל הררי.</p></div>
<figure class="portrait"><img src="/assets/img/liran-410.webp" width="410" height="512" alt="ד״ר לירן רז" loading="eager"></figure>
</div></header>
<section class="section"><div class="wrap narrow prose">
<h2>בקצרה</h2>
<p>ד״ר לירן רז (בשמו המלא לירן שמואל יאיר רז שטיינקריצר) הוא ד״ר למדעי הטבע והסביבה. התואר הוענק לו ב־2026, אחרי 14 שנות מחקר מקיף בתחום הסביבה והקיימות. מחקר הדוקטורט שלו, שנעשה בחוג לניהול משאבי טבע וסביבה באוניברסיטת חיפה, עסק בחשיפה לשדות מגנטיים בתדר נמוך (ELF), ובמיוחד בפער בין החשיפה שנמדדת בפועל לבין החשיפה שאנשים מדמיינים.</p>
<p>הוא החל את דרכו המקצועית בעתודה הטכנולוגית ובחיל האוויר, עבר לפיתוח ולהנדסת RF ומיקרוגל בתעשייה, ובתחילת שנות האלפיים ייסד את רזאור הנדסה וייעוץ. היום הוא מנכ״ל רזאור וקבוצת ויטל הררי, קבוצה שמרכזת תחת קורת גג אחת ייעוץ בתחומי קרינה, אקוסטיקה, בנייה ירוקה, דירוג אנרגטי, מיקרו־אקלים, הידרולוגיה וסביבה.</p>
<p>לאורך השנים סייע ומסייע ליזמים רבים להגשים פרויקטים, מבנייני מגורים ומוסדות חינוך ועד תשתיות ומתקני אנרגיה, בשילוב שמירה על הסביבה, על הבריאות, על איכות החיים ועל קיימות. בעיניו אלה לא שני צדדים של מתרס: פרויקט שמתוכנן נכון מההתחלה הוא גם פרויקט שעובר רישוי מהר יותר.</p>
<h2>חינוך והעברת ידע</h2>
<p>חלק גדול מהעשייה של ד״ר רז הוא הוראה. הוא שימש מרצה ומדריך בכיר בקורס להכשרת מודדי קרינה מטעם המשרד להגנת הסביבה, ופיתח יחד עם המשרד תוכנית להכשרת מהנדסים במדידות קרינה. הוא פיתח את ״חיים בשלום עם הטכנולוגיה״, תוכנית חינוכית לבתי ספר על שימוש מושכל בטכנולוגיה, ומרצה לממוני סביבה ובטיחות, למהנדסים ולצוותי תכנון.</p>
<p>המאמרים באתר הם המשך של אותה גישה: להסביר רגולציה מסובכת בשפה פשוטה, עם מקור לכל נתון, כדי שיזמים, מתכננים ודיירים יוכלו לקבל החלטות טובות יותר.</p>
<h2>השכלה</h2>
<ul class="tl" role="list">
 <li><span class="yr">2026</span>ד״ר, מדעי הטבע והסביבה. מחקר הדוקטורט, בחוג לניהול משאבי טבע וסביבה באוניברסיטת חיפה, עסק בחשיפה לשדות מגנטיים בתדר נמוך (ELF).</li>
 <li><span class="yr">2011</span>MBA במנהל עסקים, אוניברסיטת אריאל (אז המרכז האוניברסיטאי אריאל).</li>
 <li><span class="yr">2009</span>B.Sc. בהנדסת תעשייה וניהול, אוניברסיטת אריאל (אז המרכז האוניברסיטאי אריאל).</li>
 <li><span class="yr">1997</span>הנדסאי אלקטרוניקה ומחשבים, מכללת הרמלין להנדסה, נתניה, במסגרת העתודה.</li>
</ul>
<h2>מסלול מקצועי</h2>
<ul class="tl" role="list">
 <li><span class="yr">היום</span>מנכ״ל רזאור הנדסה וייעוץ בע״מ וקבוצת ויטל הררי.</li>
 <li><span class="yr">2007 עד 2022</span>סגן נשיא להנדסה ב־Razorr Lifesaver Radiation Solutions.</li>
 <li><span class="yr">2002 עד 2007</span>מהנדס יישומים RF ומיקרוגל, לבנון את קוגן.</li>
 <li><span class="yr">2000 עד 2002</span>מחקר ופיתוח, אורזיב.</li>
 <li><span class="yr">1997 עד 2000</span>טכנאי בחיל האוויר, מצ״א 108.</li>
</ul>
<p class="fnote">התאריכים לפי פרופיל ה־ORCID של ד״ר רז ({src("orcid", "orcid.org")}).</p>
<h2>היתרים והכשרות</h2>
<ul>
 <li>היתר מדידה מהמשרד להגנת הסביבה לשדות מגנטיים מרשת החשמל (ELF), מס׳ 3000-01-4.</li>
 <li>היתר מדידה מהמשרד להגנת הסביבה לקרינה בתדרי רדיו (RF), מס׳ 3000-02-5.</li>
 <li>קורס בטיחות במתקנים ובמערכות פולטות קרינה בתדרי רדיו, המרכז למחקר גרעיני שורק.</li>
 <li>קורסים של חיל האוויר במערכות שידור וקליטה, אנטנות ומעבר גלים, ואינטגרציה של מערכות קשר.</li>
</ul>
<p>מספרי ההיתרים מופיעים בדוחות מדידה שפרסמו רשויות, למשל {src("nz2024b", "דוח לבית ספר בנס ציונה, 2024")}, ובמרשם בעלי היתרי המדידה של {src("nir_permit", "המשרד להגנת הסביבה")}.</p>
<h2>חוות דעת מומחה</h2>
<p>ד״ר רז כותב חוות דעת מומחה לבתי משפט, לרשויות מקומיות, למשרד הביטחון ולגופים פרטיים, בתחומי הקרינה, הרעש והסביבה. <a href="/expert-witness/">על חוות הדעת ודרך העבודה</a>.</p>
<h2>פרופילים מחקריים</h2>
<ul>
 <li>{src("orcid", "ORCID 0000-0003-3894-1781")}</li>
 <li>{src("cris", "פרופיל החוקר באוניברסיטת חיפה")}</li>
 <li>{src("sciprofiles", "SciProfiles")}</li>
 <li><a href="https://www.scilit.com/scholars/20361965" rel="noopener">Scilit</a></li>
</ul>
</div></section>
{cta_block("לשיחת היכרות", "רוצים לבדוק אם ד״ר רז הוא האיש המתאים לפרויקט, לחוות דעת או להרצאה? כתבו לנו.")}'''
    ld = [c["person_ld"]("he"), c["org_ld"](),
          {"@type": "ProfilePage", "url": canon("/about/"), "name": "על ד״ר לירן רז", "mainEntity": {"@id": PERSON_ID}, "inLanguage": "he", "dateModified": c["TODAY"]}]
    page("/about/", "he", "על ד״ר לירן רז: קורות חיים, השכלה ומסלול מקצועי",
         "ד״ר לירן רז, ד״ר (2026) למדעי הטבע והסביבה, מנכ״ל רזאור הנדסה וייעוץ: השכלה, מסלול מקצועי, היתרי מדידה, הוראה ופרופילים מחקריים.",
         body, alt="/en/about/", ld=ld, crumbs=[("/", "דף הבית"), ("/about/", "על ד״ר רז")], og_type="profile")

    # ------------------------------------------------------------------ EXPERTISE INDEX
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">תחומי מומחיות</p><h1>תחומי המומחיות של ד״ר לירן רז</h1>
<p class="lead">כל אחד מהתחומים האלה משפיע על היתר הבנייה, על האכלוס ועל החיים בבניין. בדף של כל תחום תמצאו מה אנחנו עושים, על איזו רגולציה זה נשען ומתי כדאי לפנות.</p></div></header>
<section class="section"><div class="wrap"><h2 class="sr-only">כל התחומים</h2>{c["cards_expertise"]("he")}</div></section>
<section class="section alt"><div class="wrap narrow prose">
<h2>שירותי קרינה מהאתר הקודם</h2>
<p>הדפים הבאים עברו מהאתר הקודם ועודכנו לרגולציה של היום:</p>
<ul>
<li><a href="/מומחה-קרינה/">מומחה קרינה</a></li><li><a href="/מדידות-קרינה/">מדידות קרינה</a></li><li><a href="/בדיקות-קרינה/">בדיקות קרינה בבית ובעסק</a></li>
<li><a href="/ייעוץ-קרינה/">ייעוץ קרינה בתכנון</a></li><li><a href="/תאימות-אלקטרומגנטית/">תאימות אלקטרומגנטית (EMC)</a></li><li><a href="/המלצות-בריאות/">ספי חשיפה והמלצות רשמיות</a></li>
</ul></div></section>
{cta_block()}'''
    page("/expertise/", "he", "תחומי מומחיות: קרינה, אקוסטיקה, בנייה ירוקה וסביבה",
         "קרינה בלתי מייננת, אקוסטיקה ורעש, בנייה ירוקה ת״י 5281, דירוג אנרגטי ת״י 5282, מיקרו־אקלים, נגר, סקרים סביבתיים ותשתיות. ד״ר לירן רז ורזאור הנדסה וייעוץ.",
         body, alt="/en/expertise/", crumbs=[("/", "דף הבית"), ("/expertise/", "תחומי מומחיות")])

    # ------------------------------------------------------------------ EXPERTISE PAGES
    for x in EXP:
        regs = "".join(f'<li><p>{E(t)}</p><p class="src">מקור: {src(k, l)}</p></li>' for t, k, l in x["he_reg"])
        rel = by_cat(x["cat"], 3)
        rel_html = f'<h2>מאמרים בנושא</h2><ul class="grid g3" role="list">{"".join(c["article_card"](a) for a in rel)}</ul><p><a href="/articles/#cat-{x["cat"]}">לכל המאמרים בנושא {E(CATS[x["cat"]][0])}</a></p>' if rel else ""
        extra = ""
        if x["slug"] == "radiation":
            extra = '''<div class="box note"><h3>דפי קרינה נוספים</h3><ul><li><a href="/מדידות-קרינה/">מדידות קרינה</a></li><li><a href="/בדיקות-קרינה/">בדיקות קרינה בבית ובעסק</a></li><li><a href="/ייעוץ-קרינה/">ייעוץ קרינה בתכנון</a></li><li><a href="/תאימות-אלקטרומגנטית/">תאימות אלקטרומגנטית</a></li><li><a href="/המלצות-בריאות/">ספי חשיפה והמלצות רשמיות</a></li></ul></div>'''
        body = f'''<header class="phead"><div class="wrap">{icon(x["icon"], "ic lg")}<p class="eyebrow">{E(x["he_name"])}</p><h1>{E(x["he_title"])}</h1>
<p class="lead">{E(x["he_lead"])}</p></div></header>
<section class="section"><div class="wrap split">
<div><h2>מה אנחנו עושים</h2><ul class="checks">{"".join(f"<li>{E(i)}</li>" for i in x["he_do"])}</ul></div>
<div class="box"><h2>מתי כדאי לפנות</h2><ul>{"".join(f"<li>{E(i)}</li>" for i in x["he_when"])}</ul>{extra}</div>
</div></section>
<section class="section alt"><div class="wrap narrow"><h2>הרגולציה, בקצרה ועם מקורות</h2><ul class="regs" role="list">{regs}</ul>
<p class="fnote">הסיכום כאן כללי. לפני החלטה בפרויקט צריך לבדוק את הנוסח העדכני של החקיקה, התקן או ההנחיה.</p></div></section>
<section class="section"><div class="wrap">{rel_html}</div></section>
{cta_block()}'''
        ld = {"@type": "Service", "name": x["he_name"], "serviceType": x["he_name"], "provider": {"@id": c["ORG_ID"]},
              "areaServed": {"@type": "Country", "name": "Israel"}, "description": x["he_desc"], "url": canon(f"/expertise/{x['slug']}/")}
        page(f"/expertise/{x['slug']}/", "he", x["he_title"], x["he_desc"], body,
             ld=[ld, c["org_ld"](), c["person_ld"]("he")], crumbs=[("/", "דף הבית"), ("/expertise/", "תחומי מומחיות"), (f"/expertise/{x['slug']}/", x["he_name"])])

    # ------------------------------------------------------------------ EXPERT WITNESS
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">חוות דעת מומחה</p><h1>חוות דעת מומחה בקרינה, רעש וסביבה</h1>
<p class="lead">כשמחלוקת מגיעה לבית משפט, לוועדת ערר או לשולחן של רשות, צריך מישהו שמדד, שיודע להסביר מה המספרים אומרים, ושמוכן לעמוד מאחורי זה בחקירה נגדית.</p></div></header>
<section class="section"><div class="wrap split">
<div class="prose">
<h2>במה אני כותב חוות דעת</h2>
<ul>
<li>שדות מגנטיים מחדרי שנאים, לוחות חשמל, קווי מתח ותחנות משנה</li>
<li>קרינת RF ממתקני שידור, אנטנות סלולריות וציוד אלחוטי</li>
<li>רעש ממערכות מכניות, מזגנים, משאבות, עסקים ותחבורה, ובידוד אקוסטי בין דירות</li>
<li>עמידה בדרישות בנייה ירוקה ודירוג אנרגטי</li>
<li>נספחים סביבתיים, נגר ומיקרו־אקלים בהליכי תכנון</li>
<li>ביקורת על דוחות ומדידות של צד שכנגד</li>
</ul>
<p>חוות הדעת נכתבות לבתי משפט, לרשויות מקומיות, למשרד הביטחון ולגופים פרטיים.</p>
</div>
<div class="box note">
<h2>איך אני עובד</h2>
<ol>
<li>שיחה ראשונה וקריאת החומר. אני אומר מוקדם אם יש לי מה לתרום, וגם אם אין.</li>
<li>הגדרת השאלה המקצועית. חוות דעת טובה עונה על שאלה אחת ברורה, לא על הכול.</li>
<li>מדידה או בדיקה, לפי הנהלים של המשרד להגנת הסביבה ולפי התקן הרלוונטי.</li>
<li>כתיבה ברורה: עובדות, שיטה, ממצאים ומסקנה, עם מקור לכל טענה.</li>
<li>עדות בבית המשפט ומענה לשאלות הבהרה, כשצריך.</li>
</ol>
</div>
</div></section>
<section class="section alt"><div class="wrap narrow prose">
<h2>למה זה עובד</h2>
<p>היתרי המדידה שלי מהמשרד להגנת הסביבה (ELF מס׳ 3000-01-4 ו־RF מס׳ 3000-02-5) מאפשרים לבצע מדידה רשמית ולא רק לפרש מדידה של אחרים. הרקע המחקרי מאפשר לי לבחון גם את השיטה: איפה מדדו, מתי, באיזה עומס ומה אי־הוודאות.</p>
<p>אני לא כותב חוות דעת שמכריעה מראש לטובת מי שהזמין אותה. אם הנתונים לא תומכים בעמדה, אגיד את זה בשלב הראשון, לפני שהושקעו כסף וזמן.</p>
<h2>מה להכין לפגישה</h2>
<ul><li>כתבי טענות או מכתב דרישה, אם יש</li><li>דוחות מדידה קודמים, היתרים, תוכניות</li><li>לוח זמנים: מועד הגשה ומועד דיון</li></ul>
</div></section>
{cta_block("צריכים חוות דעת?", "תארו בקצרה את המקרה ואת המועדים. נחזור אליכם בהקדם.")}'''
    ld = {"@type": "Service", "name": "חוות דעת מומחה בקרינה, רעש וסביבה", "provider": {"@id": PERSON_ID}, "areaServed": "IL", "url": canon("/expert-witness/")}
    page("/expert-witness/", "he", "חוות דעת מומחה קרינה ורעש לבית משפט",
         "ד״ר לירן רז כותב חוות דעת מומחה בתחומי קרינה בלתי מייננת, רעש ואקוסטיקה וסביבה לבתי משפט, לרשויות ולגופים פרטיים. בעל היתרי מדידה ELF ו־RF.",
         body, alt="/en/expert-witness/", ld=[ld, c["person_ld"]("he")], crumbs=[("/", "דף הבית"), ("/expert-witness/", "חוות דעת מומחה")])

    # ------------------------------------------------------------------ RESEARCH
    reports = "".join(f'<li><a href="{r["url"]}" rel="noopener">{E(r["he"])}</a>, {E(r["pub_he"])}, {E(r["date"])}</li>' for r in c["PUBLIC_REPORTS"])
    pres = "".join(f'<li><a href="{p["url"]}" rel="noopener">{E(p["title_he"])}</a>, {E(p["date_he"])}. {E(p["sum_he"])}</li>' for p in PRESENTATIONS)
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">מחקר</p><h1>מחקר ופרסומים</h1>
<p class="lead">המחקר של ד״ר לירן רז שואל איך נראית החשיפה לשדות אלקטרומגנטיים בחיים האמיתיים, במשרד, ברכבת ובשכונה, ואיך היא קשורה לתחושות של אנשים ולאיכות החיים שלהם.</p></div></header>
<section class="section"><div class="wrap narrow">
<h2>מאמרים בכתבי עת שפיטים</h2>
{c["pub_list"]("he")}
<p class="fnote">כל המאמרים פורסמו בגישה פתוחה בכתב העת Sustainability של MDPI. רשימה מעודכנת נמצאת ב־{src("orcid", "ORCID")}.</p>
</div></section>
<section class="section alt"><div class="wrap narrow prose">
<h2>דוקטורט</h2>
<p>ד״ר (2026), מדעי הטבע והסביבה. התואר הוענק אחרי 14 שנות מחקר מקיף בתחום הסביבה והקיימות. מחקר הדוקטורט עסק בחשיפה לשדות מגנטיים בתדר נמוך (ELF).</p>
<h2>עבודת מחקר באוניברסיטת חיפה (2017)</h2>
<p lang="en" dir="ltr"><a href="https://books.google.com/books/about/Elf_MF_Exposure_Actual_and_Perceived_and.html?id=dcfO0QEACAAJ" rel="noopener">ELF-MF Exposure, Actual and Perceived, and Non-Specific Health Symptoms Among Employees in a Large Office Building in Tel Aviv, Israel</a></p>
<p>אוניברסיטת חיפה, החוג לניהול משאבי טבע וסביבה, 2017. העבודה בחנה את החשיפה שנמדדה בפועל ואת החשיפה שהעובדים דיווחו עליה, והיא הבסיס למאמר שפורסם ב־2022.</p>
<h2>הרצאות בכנסים</h2>
<ul>{pres}</ul>
<h2>תחומי מחקר</h2>
<ul><li>חשיפה בפועל וחשיפה נתפסת לשדות מגנטיים בתדר נמוך</li><li>שדות מגנטיים בתחבורה חשמלית, ברכבות AC ו־DC</li><li>רווחה ואיכות חיים בעיר, בהקשר של סביבה ותשתיות</li><li>שיטות מדידה ונרמול לעומס</li></ul>
<h2>דוחות מקצועיים שפורסמו לציבור</h2>
<p>דוחות מדידה שד״ר רז הכין ושהרשויות פרסמו באתריהן:</p>
<ul>{reports}</ul>
<h2>פרופילים</h2>
<ul><li>{src("orcid", "ORCID 0000-0003-3894-1781")}</li><li>{src("cris", "פרופיל באוניברסיטת חיפה")}</li><li>{src("sciprofiles", "SciProfiles")}</li><li><a href="https://www.scilit.com/scholars/20361965" rel="noopener">Scilit</a></li></ul>
</div></section>
{cta_block("שיתוף פעולה מחקרי", "חוקרים, רשויות וגופים שמעוניינים במדידות שדה או בשיתוף פעולה מחקרי מוזמנים לפנות.")}'''
    page("/research/", "he", "מחקר ופרסומים: שדות ELF, חשיפה ואיכות חיים",
         "המחקר של ד״ר לירן רז: מאמרים שפיטים ב־Sustainability על חשיפה לשדות מגנטיים במשרדים וברכבות ועל רווחה בעיר, עבודת מחקר מאוניברסיטת חיפה ודוחות מדידה ציבוריים.",
         body, alt="/en/research/", ld=c["pub_ld"]() + [c["person_ld"]("he")], crumbs=[("/", "דף הבית"), ("/research/", "מחקר")])

    # ------------------------------------------------------------------ ARTICLES
    order = ["radiation", "acoustics", "green", "energy", "microclimate", "hydrology", "environmental", "practice"]
    filt = "".join(f'<li><a href="#cat-{k}">{E(CATS[k][0])} ({sum(1 for a in arts if a["cat"] == k)})</a></li>' for k in order)
    blocks = ""
    for k in order:
        lst = [a for a in arts if a["cat"] == k]
        if not lst:
            continue
        blocks += f'<section class="cat-block" id="cat-{k}" aria-labelledby="h-{k}"><h2 id="h-{k}">{E(CATS[k][0])}</h2><ul class="grid g3" role="list">{"".join(c["article_card"](a) for a in lst)}</ul></section>'
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">מאמרים</p><h1>מאמרים מקצועיים</h1>
<p class="lead">{n_art} מאמרים מאת ד״ר לירן רז על קרינה, רעש, בנייה ירוקה, אנרגיה, מיקרו־אקלים, נגר וסביבה. כל מאמר כולל הפניה למקור הרשמי של כל נתון.</p></div></header>
<section class="section"><div class="wrap"><nav aria-label="נושאים"><ul class="filters" role="list">{filt}</ul></nav>{blocks}
<p class="fnote">אפשר להירשם לעדכונים דרך <a href="/feed.xml">פיד ה־RSS</a>.</p></div></section>'''
    ld = {"@type": "CollectionPage", "name": "מאמרים מקצועיים", "url": canon("/articles/"), "author": {"@id": PERSON_ID},
          "hasPart": [{"@type": "Article", "headline": a["title"], "url": canon(f"/articles/{a['slug']}/")} for a in arts]}
    page("/articles/", "he", "מאמרים מקצועיים על קרינה, רעש, בנייה ירוקה וסביבה",
         f"{n_art} מאמרים של ד״ר לירן רז: סקרי קרינה, תקנות אקוסטיקה, ת״י 5281 ות״י 5282, מיקרו־אקלים, נגר ונספחים סביבתיים, בשפה ברורה ועם מקורות.",
         body, ld=ld, crumbs=[("/", "דף הבית"), ("/articles/", "מאמרים")])

    for a in arts:
        rel = by_cat(a["cat"], 3, exclude=a["slug"])
        also = ""
        if a["also"]:
            also = '<div class="box also"><h3>המאמר פורסם גם ב־</h3><ul>' + "".join(f'<li><a href="{u}" rel="noopener">{E(n)}</a></li>' for n, u in a["also"]) + '</ul></div>'
        exp = next((x for x in EXP if x["cat"] == a["cat"]), None)
        exp_box = f'<div class="box note"><h3>{E(exp["he_name"])}</h3><p>{E(exp["he_short"])}</p><p><a href="/expertise/{exp["slug"]}/">לדף התחום</a></p></div>' if exp else ""
        body = f'''<article class="wrap section">
<header class="art-head"><p class="eyebrow"><a href="/articles/#cat-{a["cat"]}">{E(CATS[a["cat"]][0])}</a></p><h1>{E(a["title"])}</h1>
<p class="lead">{E(a["desc"])}</p>
<div class="byline"><img src="/assets/img/liran-280.webp" width="52" height="52" alt="" loading="lazy"><p>מאת <a href="/about/"><strong>ד״ר לירן רז</strong></a><br><time datetime="{a["date"]}">{he_date(a["date"])}</time> · {a["minutes"]} דקות קריאה</p></div>
</header>
<div class="art-layout">
<div class="prose">{a["html"]}
<div class="box note"><p><strong>על הכותב:</strong> ד״ר לירן רז הוא ד״ר למדעי הטבע והסביבה ומנכ״ל רזאור הנדסה וייעוץ וקבוצת ויטל הררי, בעל היתרי מדידה ELF ו־RF מהמשרד להגנת הסביבה. <a href="/about/">עוד עליו</a>.</p>
<p class="fnote">המאמר נועד למידע כללי ואינו תחליף לייעוץ מקצועי בפרויקט מסוים. לפני החלטה יש לבדוק את הנוסח העדכני של החקיקה, התקן או ההנחיה.</p></div>
</div>
<aside class="aside" aria-label="מידע נוסף">{exp_box}{also}<div class="box"><h3>שאלה על הנושא?</h3><p><a href="/contact/">פנו אלינו</a> או התקשרו <a href="tel:{c["PHONE_TEL"]}" dir="ltr">{c["PHONE"]}</a>.</p></div></aside>
</div>
</article>
{"<section class='section alt'><div class='wrap'><h2>מאמרים נוספים בנושא</h2><ul class='grid g3' role='list'>" + "".join(c["article_card"](r) for r in rel) + "</ul></div></section>" if rel else ""}'''
        ld = {"@type": "Article", "headline": a["title"][:110], "description": a["desc"], "inLanguage": "he",
              "datePublished": a["date"], "dateModified": a["date"], "author": {"@id": PERSON_ID},
              "publisher": {"@id": c["ORG_ID"]}, "mainEntityOfPage": canon(f"/articles/{a['slug']}/"),
              "image": DOMAIN + "/assets/img/og.png", "wordCount": a["words"], "articleSection": CATS[a["cat"]][0]}
        if a["also"]:
            ld["sameAs"] = [u for n, u in a["also"]]
        page(f"/articles/{a['slug']}/", "he", a["seo_title"] or a["title"], a["desc"], body, ld=[ld, c["person_ld"]("he"), c["org_ld"]()],
             crumbs=[("/", "דף הבית"), ("/articles/", "מאמרים"), (f"/articles/{a['slug']}/", a["title"])], og_type="article")

    # ------------------------------------------------------------------ MEDIA
    items = ""
    for m in MEDIA:
        thumb = f'<a class="thumb" href="{m["url"]}" rel="noopener" aria-label="לצפייה בסרטון ב־YouTube: {E(m["title_he"])}"><img src="{m["thumb"]}" width="480" height="270" alt="" loading="lazy"><span class="play">{icon("play")}</span></a>' if m.get("thumb") else f'<span>{icon("mic" if m["kind"] == "video" else "doc", "ic lg mic")}</span>'
        u2 = f' · <a href="{m["url2"]}" rel="noopener">{E(m["url2_he"])}</a>' if m.get("url2") else ""
        label = "לצפייה ב־YouTube" if m["kind"] == "video" else "לכתבה המקורית"
        items += f'''<li class="mitem" id="m-{m["date"]}">{thumb}<div><p class="meta"><bdi>{E(m["outlet_he"])}</bdi> · <bdi><time datetime="{m["date"]}">{E(m["date_he"])}</time></bdi></p><h3>{E(m["title_he"])}</h3><p>{E(m["sum_he"])}</p><p><a href="{m["url"]}" rel="noopener">{label}</a>{u2}</p></div></li>'''
    profs = "".join(f'<li><a href="{p["url"]}" rel="noopener">{E(p["title_he"])}</a>, {E(p["outlet"])}, {E(p["date_he"])}</li>' for p in PROFILES)
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">בתקשורת</p><h1>בתקשורת, בהרצאות ובכנסים</h1>
<p class="lead">ראיונות, כתבות והופעות שבהם השתתף ד״ר לירן רז. כל פריט כאן נבדק מול המקור, ולכל אחד יש קישור לפרסום המקורי.</p></div></header>
<section class="section"><div class="wrap narrow">
<h2>ראיונות וכתבות</h2>
<ul class="mlist" role="list">{items}</ul>
<p class="fnote">הסרטון מוצג כתמונה מקומית עם קישור, ולא כנגן מוטמע, כדי שהאתר לא יטען תוכן חיצוני. התקצירים נכתבו על ידינו. הכתבות עצמן משקפות את עמדת הכותבים וכלי התקשורת.</p>
</div></section>
<section class="section alt"><div class="wrap narrow prose">
<h2>הרצאות והוראה</h2>
<ul>
<li>מרצה ומדריך בכיר בקורס להכשרת מודדי קרינה מטעם המשרד להגנת הסביבה.</li>
<li>פיתוח תוכנית להכשרת מהנדסים במדידות קרינה, יחד עם המשרד להגנת הסביבה.</li>
<li>״חיים בשלום עם הטכנולוגיה״, תוכנית חינוכית לבתי ספר על שימוש מושכל בטכנולוגיה.</li>
<li>הרצאות לממוני סביבה ובטיחות, למהנדסים ולצוותי תכנון.</li>
</ul>
<h2>כנסים</h2>
<ul>{pres}</ul>
<h2>פרופילים וכתבות נוספות</h2>
<ul>{profs}</ul>
<h2>הזמנת הרצאה או ראיון</h2>
<p>עיתונאים, מארגני כנסים ומוסדות חינוך מוזמנים <a href="/contact/">לפנות דרך טופס יצירת הקשר</a>.</p>
</div></section>'''
    ld = {"@type": "CollectionPage", "name": "ד״ר לירן רז בתקשורת", "url": canon("/media/"), "about": {"@id": PERSON_ID},
          "hasPart": [({"@type": "VideoObject", "name": m["title_he"], "uploadDate": m["date"], "url": m["url"], "thumbnailUrl": DOMAIN + m["thumb"], "description": m["sum_he"]}
                       if m["kind"] == "video" else {"@type": "NewsArticle", "headline": m["title_he"], "datePublished": m["date"], "url": m["url"],
                                                     "publisher": {"@type": "Organization", "name": m["outlet_he"]}}) for m in MEDIA]}
    page("/media/", "he", "ד״ר לירן רז בתקשורת: ראיונות, כתבות והרצאות",
         "ראיונות, כתבות, הרצאות והופעות בכנסים של ד״ר לירן רז, מומחה לקרינה, אקוסטיקה ובנייה ירוקה. כל פריט עם תקציר וקישור למקור.",
         body, alt="/en/media/", ld=[ld, c["person_ld"]("he")], crumbs=[("/", "דף הבית"), ("/media/", "בתקשורת")])

    # ------------------------------------------------------------------ CONTACT
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">צור קשר</p><h1>יצירת קשר</h1>
<p class="lead">לפניות בנושא פרויקטים, חוות דעת, הרצאות וראיונות. הפניות מגיעות למשרד רזאור הנדסה וייעוץ.</p></div></header>
<section class="section"><div class="wrap cgrid">
<div>
<h2>פרטי המשרד</h2>
<ul class="clist" role="list">
<li>{icon("phone")}<div><strong>טלפון</strong><br><a href="tel:{c["PHONE_TEL"]}" dir="ltr">{c["PHONE"]}</a></div></li>
<li>{icon("mail")}<div><strong>דוא״ל</strong><br><a href="mailto:{c["EMAIL"]}" dir="ltr">{c["EMAIL"]}</a></div></li>
<li>{icon("pin")}<div><strong>כתובת</strong><br>{c["ADDRESS_HE"]}<br><a href="https://www.google.com/maps/search/?api=1&amp;query=%D7%96%27%D7%91%D7%95%D7%98%D7%99%D7%A0%D7%A1%D7%A7%D7%99+61+%D7%A4%D7%AA%D7%97+%D7%AA%D7%A7%D7%95%D7%95%D7%94" rel="noopener">פתיחה במפות Google</a></div></li>
</ul>
<h2>איך מגיעים</h2>
<p>המשרד נמצא במגדל ב.ס.ר סיטי C, ברחוב ז׳בוטינסקי 61 בפתח תקווה, בקומה 23.</p>
<p><a href="{SRC["razore"]}" rel="noopener">לאתר רזאור הנדסה וייעוץ</a> · <a href="{SRC["vital"]}" rel="noopener">לאתר קבוצת ויטל הררי</a></p>
</div>
<div><h2>טופס פנייה</h2>{c["contact_form"]("he")}</div>
</div></section>'''
    ld = {"@type": "ContactPage", "url": canon("/contact/"), "name": "יצירת קשר", "about": {"@id": PERSON_ID},
          "mainEntity": c["org_ld"]()}
    page("/contact/", "he", "יצירת קשר עם ד״ר לירן רז", "ליצירת קשר עם ד״ר לירן רז ורזאור הנדסה וייעוץ: טלפון 03-6022210, info@razore.co.il, ז׳בוטינסקי 61, ב.ס.ר סיטי C, קומה 23, פתח תקווה.",
         body, alt="/en/contact/", ld=ld, crumbs=[("/", "דף הבית"), ("/contact/", "צור קשר")])

    legal_he(c)
    legacy_he(c, cta_block)

    # ------------------------------------------------------------------ SITEMAP + 404
    exp_li = "".join(f'<li><a href="/expertise/{x["slug"]}/">{E(x["he_name"])}</a></li>' for x in EXP)
    art_li = "".join(f'<li><a href="/articles/{a["slug"]}/">{E(a["title"])}</a></li>' for a in arts)
    body = f'''<header class="phead"><div class="wrap"><h1>מפת האתר</h1></div></header>
<section class="section"><div class="wrap smap">
<h2>דפים ראשיים</h2><ul><li><a href="/">דף הבית</a></li><li><a href="/about/">על ד״ר רז</a></li><li><a href="/expertise/">תחומי מומחיות</a></li><li><a href="/expert-witness/">חוות דעת מומחה</a></li><li><a href="/research/">מחקר ופרסומים</a></li><li><a href="/articles/">מאמרים</a></li><li><a href="/media/">בתקשורת</a></li><li><a href="/contact/">צור קשר</a></li></ul>
<h2>תחומי מומחיות</h2><ul>{exp_li}<li><a href="/מומחה-קרינה/">מומחה קרינה</a></li><li><a href="/מדידות-קרינה/">מדידות קרינה</a></li><li><a href="/בדיקות-קרינה/">בדיקות קרינה</a></li><li><a href="/ייעוץ-קרינה/">ייעוץ קרינה</a></li><li><a href="/תאימות-אלקטרומגנטית/">תאימות אלקטרומגנטית</a></li><li><a href="/המלצות-בריאות/">ספי חשיפה והמלצות רשמיות</a></li></ul>
<h2>מאמרים</h2><ul>{art_li}</ul>
<h2>מידע משפטי</h2><ul><li><a href="/accessibility/">הצהרת נגישות</a></li><li><a href="/privacy/">מדיניות פרטיות</a></li><li><a href="/terms/">תנאי שימוש</a></li></ul>
<h2 lang="en">English</h2><ul lang="en" dir="ltr"><li><a href="/en/">Home</a></li><li><a href="/en/about/">About</a></li><li><a href="/en/expertise/">Expertise</a></li><li><a href="/en/expert-witness/">Expert witness</a></li><li><a href="/en/research/">Research</a></li><li><a href="/en/media/">Media</a></li><li><a href="/en/contact/">Contact</a></li></ul>
</div></section>'''
    page("/sitemap/", "he", "מפת האתר", "מפת האתר של ד״ר לירן רז: כל הדפים, תחומי המומחיות והמאמרים.", body, crumbs=[("/", "דף הבית"), ("/sitemap/", "מפת האתר")])

    body = f'''<section class="section"><div class="wrap narrow e404">
<p class="big" aria-hidden="true">404</p>
<h1>הדף לא נמצא</h1>
<p class="lead mx-auto">ייתכן שהקישור ישן. האתר עבר לאחרונה למבנה חדש, ורוב הכתובות הישנות מפנות לבד לדף המתאים. אם הגעתם לכאן, נסו אחד מאלה:</p>
<div class="cta jc"><a class="btn primary" href="/">לדף הבית</a><a class="btn line" href="/articles/">למאמרים</a><a class="btn line" href="/sitemap/">למפת האתר</a></div>
<p lang="en" dir="ltr" class="mt2">Page not found. <a href="/en/">English home page</a></p>
</div></section>'''
    page("/404.html", "he", "הדף לא נמצא", "הדף המבוקש לא נמצא.", body, noindex=True, body_cls="is-404", extra_head=legacy_js)


# ====================================================================== LEGAL
def legal_he(c):
    page, SRC, E = c["page"], c["SRC"], c["E"]

    def src(key, label):
        return f'<a href="{SRC[key]}" rel="noopener">{E(label)}</a>'

    body = f'''<header class="phead"><div class="wrap"><h1>הצהרת נגישות</h1><p class="lead">עודכנה ב־11 בדצמבר 2026</p></div></header>
<section class="section"><div class="wrap narrow prose">
<p>אנחנו רואים בנגישות חלק מהאחריות שלנו כלפי הציבור. האתר נבנה כך שיהיה נוח לשימוש לכל אדם, כולל אנשים עם מוגבלות, בהתאם לתקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע״ג-2013 ({src("access_regs", "נוסח התקנות")}), ולתקן הישראלי ת״י 5568, המבוסס על הנחיות {src("wcag21", "WCAG 2.1")} ברמה AA.</p>
<h2>מה עשינו באתר</h2>
<ul>
<li>מבנה כותרות היררכי, אזורי ניווט מסומנים וקישור ״דילוג לתוכן״ בראש כל דף.</li>
<li>אפשר לנווט בכל האתר במקלדת בלבד, עם סימון פוקוס ברור.</li>
<li>ניגודיות צבעים לפי רמה AA, וגופן שאפשר להגדיל עד 200% בלי לאבד תוכן.</li>
<li>טקסט חלופי לתמונות בעלות משמעות. תמונות דקורטיביות מסומנות כך שקוראי מסך מדלגים עליהן.</li>
<li>טופס יצירת קשר עם תוויות מפורשות, הודעות שגיאה שמוקראות לקוראי מסך וסימון שדות חובה.</li>
<li>האתר מותאם למסכים קטנים, מכבד את הגדרת ״הפחתת תנועה״ של מערכת ההפעלה, ולא משתמש בתוסף נגישות חיצוני.</li>
<li>הגדרת שפה וכיוון (עברית מימין לשמאל, אנגלית משמאל לימין) בכל דף.</li>
</ul>
<h2>בדיקות</h2>
<p>האתר נבדק בכלי בדיקה אוטומטיים (axe ו־Lighthouse), בבדיקה ידנית של ניווט במקלדת ובתצוגה ברוחב של מסך טלפון ושל מסך מחשב.</p>
<h2>מגבלות ידועות</h2>
<ul>
<li>חלק מהקישורים מובילים לאתרים חיצוניים (כתבי עת, אתרי ממשלה וכלי תקשורת) שאינם בשליטתנו, וייתכן שאינם נגישים במלואם.</li>
<li>חלק מהמסמכים החיצוניים שאנחנו מפנים אליהם הם קובצי PDF סרוקים.</li>
</ul>
<h2>נתקלתם בבעיה?</h2>
<p>נשמח לשמוע ולתקן. אפשר לפנות לרכז הנגישות במשרד רזאור הנדסה וייעוץ:</p>
<ul><li>טלפון: <a href="tel:{c["PHONE_TEL"]}" dir="ltr">{c["PHONE"]}</a></li><li>דוא״ל: <a href="mailto:{c["EMAIL"]}" dir="ltr">{c["EMAIL"]}</a></li><li>כתובת: {c["ADDRESS_HE"]}</li></ul>
<p>כדי שנוכל לטפל בפנייה, כתבו באיזה דף מדובר, מה ניסיתם לעשות ובאיזה דפדפן או טכנולוגיה מסייעת השתמשתם.</p>
<h2>נגישות המשרד</h2>
<p>המשרד נמצא בקומה 23 בבניין משרדים. אם תזדקקו להתאמת נגישות לפגישה, עדכנו אותנו מראש ונדאג לה.</p>
</div></section>'''
    page("/accessibility/", "he", "הצהרת נגישות", "הצהרת הנגישות של אתר ד״ר לירן רז: התאמות לפי ת״י 5568 ו־WCAG 2.1 ברמה AA, מגבלות ידועות ופרטי רכז הנגישות.",
         body, alt="/en/accessibility/", crumbs=[("/", "דף הבית"), ("/accessibility/", "הצהרת נגישות")])

    body = f'''<header class="phead"><div class="wrap"><h1>מדיניות פרטיות</h1><p class="lead">עודכנה ב־11 בדצמבר 2026</p></div></header>
<section class="section"><div class="wrap narrow prose">
<p>המדיניות מסבירה איזה מידע נאסף באתר liranraz.co.il, למה, ומה הזכויות שלכם. היא נכתבה לפי חוק הגנת הפרטיות, התשמ״א-1981, כפי שתוקן בתיקון מס׳ 13 ({src("privacy_law", "נוסח החוק")}), ולפי ההנחיות של {src("privacy_authority", "הרשות להגנת הפרטיות")}.</p>
<h2>מי אחראי למידע</h2>
<p>בעל השליטה במאגר הוא רזאור הנדסה וייעוץ בע״מ, {c["ADDRESS_HE"]}. לכל שאלה בנושא פרטיות: <a href="mailto:{c["EMAIL"]}" dir="ltr">{c["EMAIL"]}</a>, טלפון <a href="tel:{c["PHONE_TEL"]}" dir="ltr">{c["PHONE"]}</a>.</p>
<h2>מה אנחנו אוספים</h2>
<p><strong>גלישה רגילה:</strong> האתר לא משתמש בעוגיות, לא מפעיל כלי ניתוח תנועה, פיקסלים או כלי מעקב של צד שלישי, ולא טוען גופנים, סרטונים או סקריפטים משרתים חיצוניים. שרת האחסון (GitHub Pages) רושם נתונים טכניים כמו כתובת IP לצורכי אבטחה ותפעול, לפי {src("github_privacy", "מדיניות הפרטיות של GitHub")}.</p>
<p><strong>טופס יצירת קשר:</strong> כשאתם שולחים את הטופס, אנחנו מקבלים את השם, כתובת הדוא״ל, הטלפון (אם מסרתם), נושא הפנייה ותוכנה. אין חובה חוקית למסור את המידע, אבל בלי שם, דוא״ל ותוכן לא נוכל לענות.</p>
<h2>למה אנחנו משתמשים במידע</h2>
<p>רק כדי לענות על הפנייה ולנהל את הקשר המקצועי שנוצר בעקבותיה. לא נשלח דיוור שיווקי בלי הסכמה נפרדת, ולא נמכור או נעביר את המידע לאחרים למטרות שיווק.</p>
<h2>מי מעבד את המידע עבורנו</h2>
<ul>
<li><strong>FormSubmit</strong> ({src("formsubmit", "formsubmit.co")}): השירות מעביר את תוכן הטופס בדוא״ל אל המשרד. השרתים שלו נמצאים מחוץ לישראל, ולכן המידע עובר לחו״ל לצורך זה בלבד.</li>
<li><strong>GitHub Pages:</strong> אחסון האתר.</li>
<li>תיבות הדוא״ל של המשרד, אצל ספק הדוא״ל של רזאור.</li>
</ul>
<h2>כמה זמן המידע נשמר</h2>
<p>פניות נשמרות בתיבת הדוא״ל של המשרד כל עוד הן נחוצות לטיפול ולקשר המקצועי, ולאחר מכן נמחקות לפי הנהלים הפנימיים, אלא אם חובה חוקית מחייבת לשמור אותן זמן ארוך יותר.</p>
<h2>אבטחה</h2>
<p>האתר מוגש בחיבור מוצפן (HTTPS), הטופס נשלח בחיבור מוצפן, ומדיניות אבטחת תוכן (CSP) מגבילה את המקורות שהדפדפן רשאי לטעון. הגישה לתיבות הדוא״ל מוגבלת לעובדים שזקוקים לה.</p>
<h2>הזכויות שלכם</h2>
<p>אתם רשאים לעיין במידע שנשמר עליכם, לבקש לתקן אותו אם אינו נכון, שלם או מעודכן, ולבקש למחוק אותו. אפשר לפנות אלינו בדוא״ל או בטלפון שלמעלה, ונשיב בתוך הזמנים שקובע החוק. אם לא נעננו, אפשר לפנות לרשות להגנת הפרטיות.</p>
<h2>עדכונים</h2>
<p>אם נשנה את המדיניות, נעדכן כאן את התאריך. שינוי מהותי, כמו הוספת כלי מדידה או עוגיות, יופיע כאן לפני שייכנס לתוקף, ויחייב הסכמה כשהחוק דורש זאת.</p>
</div></section>'''
    page("/privacy/", "he", "מדיניות פרטיות", "מדיניות הפרטיות של אתר ד״ר לירן רז: בלי עוגיות ובלי מעקב, טופס יצירת קשר דרך FormSubmit, והזכויות שלכם לפי חוק הגנת הפרטיות ותיקון 13.",
         body, alt="/en/privacy/", crumbs=[("/", "דף הבית"), ("/privacy/", "מדיניות פרטיות")])

    body = f'''<header class="phead"><div class="wrap"><h1>תנאי שימוש</h1><p class="lead">עודכנו ב־11 בדצמבר 2026</p></div></header>
<section class="section"><div class="wrap narrow prose">
<p>האתר liranraz.co.il מופעל על ידי רזאור הנדסה וייעוץ בע״מ ומציג מידע על ד״ר לירן רז, על תחומי העיסוק שלו ועל המחקר שלו. השימוש באתר מהווה הסכמה לתנאים האלה.</p>
<h2>המידע באתר</h2>
<p>התוכן באתר, כולל המאמרים, נועד למידע כללי בלבד. הוא אינו ייעוץ הנדסי, משפטי או רפואי, ואינו תחליף לבדיקה מקצועית של מקרה מסוים. חקיקה, תקנים והנחיות מתעדכנים, ולכן לפני כל החלטה יש לבדוק את הנוסח העדכני מול המקור הרשמי. בכל מאמר מופיעים קישורים למקורות.</p>
<h2>קניין רוחני</h2>
<p>הטקסטים, העיצוב והאיורים באתר שייכים לרזאור הנדסה וייעוץ בע״מ או לד״ר לירן רז. מותר לצטט קטעים קצרים עם קרדיט וקישור לדף המקורי. שימוש אחר מחייב אישור בכתב. הגופנים Heebo ו־Frank Ruhl Libre מופצים ברישיון SIL Open Font License.</p>
<h2>קישורים חיצוניים</h2>
<p>האתר מקשר לאתרים של כתבי עת, משרדי ממשלה וכלי תקשורת. איננו אחראים לתוכן שלהם או למדיניות הפרטיות שלהם.</p>
<h2>אחריות</h2>
<p>אנחנו משתדלים שהמידע יהיה מדויק ומעודכן, אבל לא נישא באחריות לנזק שנגרם מהסתמכות על מידע כללי באתר בלי ייעוץ מקצועי.</p>
<h2>דין וסמכות שיפוט</h2>
<p>על התנאים חל הדין הישראלי. סמכות השיפוט הבלעדית נתונה לבתי המשפט המוסמכים במחוז תל אביב.</p>
<h2>יצירת קשר</h2>
<p><a href="mailto:{c["EMAIL"]}" dir="ltr">{c["EMAIL"]}</a>, טלפון <a href="tel:{c["PHONE_TEL"]}" dir="ltr">{c["PHONE"]}</a>.</p>
</div></section>'''
    page("/terms/", "he", "תנאי שימוש", "תנאי השימוש באתר ד״ר לירן רז: מידע כללי, קניין רוחני, קישורים חיצוניים ודין חל.",
         body, alt="/en/terms/", crumbs=[("/", "דף הבית"), ("/terms/", "תנאי שימוש")])


# ====================================================================== LEGACY HIGH-VALUE PAGES
def legacy_he(c, cta_block):
    page, SRC, E = c["page"], c["SRC"], c["E"]
    arts = c["arts"]

    def src(key, label):
        return f'<a href="{SRC[key]}" rel="noopener">{E(label)}</a>'

    rad_arts = [a for a in arts if a["cat"] == "radiation"]

    def art_links(slugs):
        lst = [a for a in rad_arts if a["slug"] in slugs] or rad_arts[:3]
        return '<ul class="grid g3" role="list">' + "".join(c["article_card"](a) for a in lst) + '</ul>'

    MOEP_RF = "https://www.gov.il/he/pages/radio_frequency_radiation"
    MOH = "https://efsharibari.health.gov.il/well-being/rational-use-of-screens/cellular-radiation/"

    def lp(path, title, h1, desc, lead, sections, slugs):
        body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">קרינה בלתי מייננת</p><h1>{h1}</h1><p class="lead">{lead}</p></div></header>
<section class="section"><div class="wrap narrow prose">{sections}
<p class="fnote">הדף עודכן בדצמבר 2026 והחליף דף באותה כתובת באתר הקודם.</p></div></section>
<section class="section alt"><div class="wrap"><h2>מאמרים קשורים</h2>{art_links(slugs)}<p><a href="/expertise/radiation/">לדף תחום הקרינה הבלתי מייננת</a></p></div></section>
{cta_block()}'''
        ld = {"@type": "Service", "name": h1, "provider": {"@id": c["ORG_ID"]}, "areaServed": "IL", "url": c["canon"](path), "description": desc}
        page(path, "he", title, desc, body, ld=[ld, c["person_ld"]("he")],
             crumbs=[("/", "דף הבית"), ("/expertise/", "תחומי מומחיות"), ("/expertise/radiation/", "קרינה"), (path, h1)])

    permits = "היתרי מדידה מהמשרד להגנת הסביבה: ELF מס׳ 3000-01-4 ו־RF מס׳ 3000-02-5"

    lp("/מומחה-קרינה/", "מומחה קרינה: ד״ר לירן רז, היתרי מדידה ELF ו־RF", "מומחה קרינה",
       "ד״ר לירן רז, מומחה קרינה בלתי מייננת: ד״ר למדעי הטבע והסביבה, בעל היתרי מדידה ELF ו־RF מהמשרד להגנת הסביבה. סקרי קרינה, ייעוץ בתכנון וחוות דעת מומחה.",
       "מומחה קרינה טוב לא מסתפק במספר על מסך. הוא יודע איפה למדוד, מתי, באיזה עומס, ומה המספר אומר בהשוואה להנחיות.",
       f'''<h2>מי אני</h2>
<p>אני ד״ר למדעי הטבע והסביבה, ומחקר הדוקטורט שלי עסק בחשיפה לשדות מגנטיים בתדר נמוך (ELF). יש לי {permits}. ברזאור הנדסה וייעוץ אני מלווה יזמים, רשויות, מוסדות חינוך ודיירים בכל שאלה של קרינה בלתי מייננת.</p>
<h2>שאלות שאני עונה עליהן</h2>
<ul><li>מה רמת השדה המגנטי בדירה שמעל חדר שנאים, ומה אפשר לעשות אם היא גבוהה מההנחיה?</li>
<li>האם תכנון החשמל בבניין חדש יעמוד בדרישות הוועדה ובאישור לאכלוס?</li>
<li>מה רמת קרינת ה־RF ליד אנטנה סלולרית שהותקנה על גג סמוך?</li>
<li>האם דוח קרינה שהוגש בתיק משפטי נעשה לפי הנהלים?</li></ul>
<h2>שאלות נפוצות</h2>
<h3>מי רשאי לבצע מדידת קרינה רשמית?</h3>
<p>רק בעל היתר מדידה מהמשרד להגנת הסביבה, לפי חוק הקרינה הבלתי מייננת, התשס״ו-2006 ({src("nir_law", "נוסח החוק")}). אפשר לבדוק בעל היתר ב{src("nir_permit", "אתר המשרד")}.</p>
<h3>מול איזה ערך משווים שדה מגנטי מרשת החשמל?</h3>
<p>המשרד להגנת הסביבה ממליץ על ערך של 4 מיליגאוס כממוצע יממתי, בתנאי צריכת חשמל אופיינית מרבית ({src("moep_nir", "המשרד להגנת הסביבה")}). פירוט נוסף בדף <a href="/המלצות-בריאות/">ספי חשיפה והמלצות רשמיות</a>.</p>
<h3>כמה זמן לוקח סקר?</h3>
<p>מדידה בדירה או במשרד נמשכת בדרך כלל שעות ספורות. הדוח נכתב אחרי נרמול התוצאות לעומס, לפי {src("nir_measure", "מדריך המדידות של המשרד")}.</p>''',
       ["03-transformer-room-radiation", "33-radiation-law-magnetic-guidelines", "27-radiation-measurement-existing-home"])

    lp("/מדידות-קרינה/", "מדידות קרינה ELF ו־RF לפי הנחיות המשרד להגנת הסביבה", "מדידות קרינה",
       "מדידות קרינה בלתי מייננת ELF ו־RF לפי חוק הקרינה והנחיות המשרד להגנת הסביבה: חדרי שנאים, קווי מתח, אנטנות סלולריות ואישורי אכלוס. ד״ר לירן רז.",
       "מדידת קרינה היא מדידה לכל דבר: מכשיר מכויל, נקודות מדידה מתועדות, רישום העומס בשעת המדידה ודוח שאפשר לבדוק.",
       f'''<h2>מה מודדים</h2>
<ul><li><strong>ELF:</strong> שדות מגנטיים בתדר רשת החשמל (50 הרץ) מחדרי שנאים, לוחות חשמל, מסלולי כבלים, קווי מתח ותחנות משנה.</li>
<li><strong>RF:</strong> קרינה בתדרי רדיו ממתקני שידור, אנטנות סלולריות, נקודות Wi-Fi וציוד אלחוטי.</li></ul>
<h2>איך נראית מדידה</h2>
<ol><li>הגדרת המטרה: היתר בנייה, אכלוס, תלונה או בדיקה יזומה.</li>
<li>תכנון נקודות המדידה על גבי תוכניות, בחדרים שבהם שוהים לאורך זמן.</li>
<li>מדידה בשטח עם מכשיר מכויל, ורישום הזרם בשעת המדידה.</li>
<li>נרמול התוצאות לעומס אופייני מרבי, לפי {src("nir_measure", "מדריך המדידות של המשרד להגנת הסביבה")}.</li>
<li>דוח עם ממצאים, השוואה להנחיות והמלצות.</li></ol>
<h2>מי רשאי למדוד</h2>
<p>לפי {src("nir_law", "חוק הקרינה הבלתי מייננת")}, מדידה רשמית מבצע רק בעל היתר מדידה. יש לי {permits}.</p>
<h2>דוגמאות לדוחות שפורסמו</h2>
<ul>{"".join(f'<li><a href="{r["url"]}" rel="noopener">{E(r["he"])}</a>, {E(r["pub_he"])}, {E(r["date"])}</li>' for r in c["PUBLIC_REPORTS"])}</ul>''',
       ["10-transformer-room-survey-stations", "11-cellular-antenna-survey", "27-radiation-measurement-existing-home"])

    lp("/בדיקות-קרינה/", "בדיקות קרינה בבית, במשרד ובגן הילדים", "בדיקות קרינה בבית ובעסק",
       "בדיקת קרינה בדירה, במשרד, בגן ילדים או בבית ספר: מה בודקים, איך מתכוננים ומה מקבלים בסוף. ד״ר לירן רז, בעל היתרי מדידה ELF ו־RF.",
       "רוב הבדיקות מתחילות בשאלה פשוטה של דיירים, הורים או מנהלים. התשובה צריכה להיות מדויקת, רגועה ומבוססת על מדידה.",
       f'''<h2>מתי מזמינים בדיקה</h2>
<ul><li>יש חדר שנאים או לוח חשמל ראשי ליד הדירה, הכיתה או המשרד.</li>
<li>הותקנה אנטנה סלולרית על גג סמוך.</li>
<li>לפני קנייה או שכירות של דירה ליד תשתית חשמל.</li>
<li>הנהלת מוסד חינוך רוצה נתונים מדודים כדי לענות להורים.</li></ul>
<h2>מה מקבלים</h2>
<p>דוח בעברית ברורה, עם מפת נקודות מדידה, הערכים שנמדדו, הערכים המנורמלים לעומס, השוואה להנחיות של {src("moep_nir", "המשרד להגנת הסביבה")} והמלצות מעשיות, אם צריך.</p>
<h2>איך מתכוננים</h2>
<ul><li>תוכנית של הדירה או של הקומה, אם יש.</li><li>מידע על מיקום חדר השנאים או הלוח, אם ידוע.</li><li>גישה לחדרים, ותיאום עם השכנים כשצריך.</li></ul>
<h2>מה הבדיקה לא עושה</h2>
<p>הבדיקה מודדת שדות ומשווה אותם להנחיות. היא לא אבחון רפואי, ואני לא נותן בה הערכות רפואיות. שאלות רפואיות צריך להפנות לגורם רפואי.</p>''',
       ["27-radiation-measurement-existing-home", "03-transformer-room-radiation", "radiation-01"])

    lp("/ייעוץ-קרינה/", "ייעוץ קרינה בתכנון: חדרי שנאים, קווי מתח והיתר בנייה", "ייעוץ קרינה בתכנון",
       "ייעוץ קרינה בשלב התכנון: מיקום חדר שנאים, סידור כבלים, מרחקים מקווי מתח, חיזוי שדות ודוח קרינה להיתר בנייה ולאכלוס. ד״ר לירן רז, רזאור.",
       "הפתרון הזול ביותר לבעיית קרינה הוא זה שמתקבל על הנייר. אחרי היציקה, כל שינוי עולה הרבה יותר.",
       f'''<h2>מה כולל הייעוץ</h2>
<ul><li>בחינת מיקום חדר השנאים, הלוחות ומסלולי הכבלים ביחס לחדרים שבהם שוהים לאורך זמן.</li>
<li>חיזוי וחישוב של השדה המגנטי הצפוי, והמלצות לסידור כבלים, הרחקה או מיגון.</li>
<li>הערכת השדות ליד קווי מתח גבוה ועליון ותחנות משנה, לפי {src("nir_facility", "השירות של המשרד להגנת הסביבה")}.</li>
<li>דוח קרינה לשלבי הרישוי, ואישור על ביצוע אמצעי ההפחתה לקראת תעודת הגמר, לפי {src("planning_folder", "אוגדן הדרישות הסביבתיות")}.</li></ul>
<h2>מתי להכניס יועץ קרינה</h2>
<p>הכי טוב בשלב הסקיצה, כשמיקום חדר השנאים עוד פתוח. בשלב מאוחר יותר עדיין אפשר לעזור, אבל האפשרויות מצטמצמות.</p>''',
       ["12-high-voltage-lines-permit", "03-transformer-room-radiation", "radiation-advanced-01"])

    lp("/תאימות-אלקטרומגנטית/", "תאימות אלקטרומגנטית (EMC): הפרעות בין מערכות", "תאימות אלקטרומגנטית (EMC)",
       "תאימות אלקטרומגנטית (EMC): איתור הפרעות בין מערכות חשמל ואלקטרוניקה, שדות עודפים מזרמים לא מאוזנים ומדידות לפתרון. ד״ר לירן רז, רזאור.",
       "תאימות אלקטרומגנטית עוסקת ביכולת של מערכות חשמל ואלקטרוניקה לפעול זו לצד זו בלי להפריע אחת לשנייה.",
       f'''<h2>מה הבעיה</h2>
<p>בבניינים מודרניים פועלות זו לצד זו מערכות חשמל, תקשורת, בקרה וציוד רגיש. כשהתכנון או הביצוע לא מאוזנים, למשל זרמים שחוזרים בנתיב לא צפוי או הארקה שלא בוצעה נכון, נוצרים שדות מגנטיים עודפים שאפשר למדוד גם רחוק ממקור החשמל, והם עלולים לגרום להפרעות בציוד.</p>
<h2>מה אני עושה</h2>
<ul><li>מדידות שדה כדי למצוא את מקור ההפרעה, ולא רק את מקום התסמין.</li>
<li>זיהוי זרמים לא מאוזנים, זרמי הארקה ומסלולי כבלים בעייתיים, יחד עם מהנדס החשמל של הבניין.</li>
<li>המלצות לתיקון ומדידת אימות אחרי הביצוע.</li></ul>
<h2>הרקע</h2>
<p>שנים של עבודה בפיתוח מערכות RF ומיקרוגל ובמערכות שידור וקליטה בחיל האוויר נתנו לי היכרות מעשית עם הפרעות אלקטרומגנטיות, משני הצדדים: מי שמשדר ומי שנפגע.</p>
<p>תקנים ישראליים בתחום התאימות האלקטרומגנטית מתפרסמים על ידי {src("standards_il", "מכון התקנים הישראלי")}.</p>''',
       ["radiation-advanced-02", "03-transformer-room-radiation", "33-radiation-law-magnetic-guidelines"])

    lp("/המלצות-בריאות/", "ספי חשיפה לקרינה והמלצות רשמיות בישראל", "ספי חשיפה והמלצות רשמיות",
       "ספי החשיפה לשדות מגנטיים ולקרינת RF שקבע המשרד להגנת הסביבה, וההמלצות הרשמיות של משרד הבריאות לשימוש מושכל בטלפון נייד, עם קישורים למקור.",
       "בדף הזה ריכזתי את ספי החשיפה וההמלצות כפי שהגופים הרשמיים מנסחים אותם, עם קישור למקור. אני לא מוסיף עליהם פרשנות רפואית.",
       f'''<h2>שדה מגנטי מרשת החשמל (ELF)</h2>
<ul><li>לשדה מגנטי מרשת החשמל המשרד להגנת הסביבה ממליץ על ערך של 4 מיליגאוס כממוצע יממתי, בתנאי צריכת חשמל אופיינית מרבית ({src("moep_nir", "המשרד להגנת הסביבה")}).</li>
<li>לחשיפה רגעית, ההנחיות הבין־לאומיות של ICNIRP משנת 2010 קובעות לציבור הרחב ערך ייחוס של 200 מיקרוטסלה (2,000 מיליגאוס) בתדר 50 הרץ ({src("icnirp_lf", "ICNIRP")}).</li></ul>
<h2>קרינה בתדרי רדיו (RF)</h2>
<p>לפי <a href="{MOEP_RF}" rel="noopener">המשרד להגנת הסביבה</a>, ההנחיות מבוססות על המלצות ICNIRP, שארגון הבריאות העולמי אימץ. המשרד פועל לפי עקרון הזהירות המונעת: להגיע לרמות הקרינה הנמוכות ביותר שאפשר להשיג בטכנולוגיה קיימת ובעלות סבירה, וליישום העיקרון נקבע סף חשיפה סביבתי. הערכים המספריים מפורטים במסמך המשרד ״טווחי בטיחות ורמות חשיפה מרביות מותרות לעניין קרינה בתדרי רדיו״ (ינואר 2009), המצורף לאותו דף.</p>
<h2>המלצות משרד הבריאות לשימוש בטלפון נייד</h2>
<p>משרד הבריאות ממליץ על זהירות מונעת בשימוש בטלפון נייד. בין ההמלצות שהוא מפרסם ({f'<a href="{MOH}" rel="noopener">אתר אפשרי בריא של משרד הבריאות</a>'}):</p>
<ul><li>שימוש באוזניה חוטית או ברמקול בזמן שיחה.</li><li>קיצור משך השיחות, במיוחד אצל ילדים.</li><li>שליחת הודעות טקסט כשאפשר, אבל לא בזמן נהיגה.</li><li>המעטה בשימוש במקומות עם קליטה חלשה, כמו מעלית.</li><li>לא להשאיר את המכשיר בטעינה ליד הגוף בלילה.</li></ul>
<h2>מה עושים עם זה</h2>
<p>אם אתם רוצים לדעת מה המצב אצלכם בפועל, הדרך היא מדידה של בעל היתר והשוואה לערכים שלמעלה. <a href="/בדיקות-קרינה/">על בדיקות קרינה בבית ובעסק</a>.</p>
<p class="fnote">הדף הזה מחליף את הדף ״המלצות בריאות״ באתר הקודם. ההמלצות כאן הן של הגופים הרשמיים, כלשונן בקירוב, ואינן ייעוץ רפואי.</p>''',
       ["33-radiation-law-magnetic-guidelines", "radiation-02", "11-cellular-antenna-survey"])
