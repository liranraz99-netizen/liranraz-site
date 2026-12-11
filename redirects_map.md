# מפת הפניות: liranraz.co.il הישן ← האתר החדש

עודכן: 11 בדצמבר 2026. מקורות: Wayback CDX לשני הדומיינים (`liranraz.co.il`, `www.liranraz.co.il`; הקבצים ב־`_source/cdx_*.txt` וב־`_source/wayback_cdx.txt`), מפת האתר הישנה (`_source/sitemap.xml`), ו־WP REST (`_source/wp/`).

## איך ההפניות עובדות ב־GitHub Pages

GitHub Pages לא תומך בהפניות 301 בצד השרת. לכן יש שלוש שכבות:

1. **דף מעודכן באותה כתובת.** לדפים הישנים בעלי ערך (מומחה קרינה, בדיקות קרינה, מדידות קרינה, ייעוץ קרינה, תאימות אלקטרומגנטית, המלצות בריאות) נבנה דף חדש ומעודכן בדיוק בכתובת הישנה. אין הפניה, ואין אובדן דירוג.
2. **דף הפניה סטטי.** לכתובות שאין להן מקבילה ישירה נבנה `index.html` קטן עם `meta refresh` ל־0 שניות, `link rel="canonical"` ליעד, `noindex` וקישור גלוי.
3. **מיפוי ב־404.** כתובות עם פרמטרים (`?p=`, `?page_id=`) ושאריות וורדפרס (`wp-content`, `wp-includes`, `wp-json`, `feed`) מגיעות ל־`404.html`, ושם `assets/js/legacy-map.js` מפנה ליעד (`location.replace`). בלי JavaScript מוצגים בדף קישורים לדפים הראשיים.

## כתובות שמופיעות בקישורים נכנסים (חובה שיעבדו)

| מקור הקישור | הכתובת שמופיעה | יעד באתר החדש |
|---|---|---|
| [דוח הכנסת 2018](https://m.knesset.gov.il/About/Building/GKDocuments/GKReport130918_1.pdf) | `www.liranraz.co.il` | `/` (דף הבית) |
| [דוח חצור הגלילית 2020](https://hatzorg.co.il/uploads/n/1613300645.9603.pdf) | `www.liranraz.co.il` | `/` |
| [קדימה־צורן](https://www.kadima-zoran.muni.il/SystemFiles/krina3.pdf) | `www.liranraz.co.il`, `info@liranraz.co.il` | `/` (והמייל דורש MX תקין) |
| [ראש העין 2022](https://www.rosh-haayin.muni.il/productImages2/500/2022/02/17/image1645080648.pdf) | `www.liranraz.co.il` | `/` |
| דוח אוניברסיטת חיפה 2021, קובץ גבעתיים (xlsx) | `www.liranraz.co.il` | `/` |
| תוצאות חיפוש של Google לדפים הישנים | `/מומחה-קרינה/`, `/about-us/` ועוד | ראו הטבלה המלאה |

הערה: `www.liranraz.co.il` צריך להפנות לדומיין הראשי. ב־GitHub Pages זה קורה אוטומטית כשקובץ CNAME מכיל `liranraz.co.il` ורשומת `www` היא CNAME אל `liranraz99-netizen.github.io`.

## מיפוי לפי מזהה וורדפרס (`?p=` / `?page_id=`)

| מזהה | יעד |
|---|---|
| 1 | `/articles/` |
| 47 | `/contact/` |
| 435, 1526, 1527, 1799 | `/` |
| 621 | `/תאימות-אלקטרומגנטית/` |
| 1282 | `/expertise/radiation/` |
| 1986 | `/בדיקות-קרינה/` |
| 2168 | `/מדידות-קרינה/` |
| 2172 | `/ייעוץ-קרינה/` |
| 2176 | `/המלצות-בריאות/` |
| 2180 | `/מומחה-קרינה/` |
| 2213 | `/about/` |

## סיכום

- 169 כתובות ייחודיות ב־CDX (נתיב + פרמטרים).
- 150 מקבלות יעד תקין: 7 דפים מעודכנים באותה כתובת, 33 דפי הפניה סטטיים, 12 קבצים קיימים (פידים, sitemap ישנים, favicon), 12 מזהי `?p=`, 85 שאריות וורדפרס ופידים דרך 404, ודף הבית.
- 19 כתובות טכניות בלי ערך לגולשים (`/.well-known/*`, `ads.txt`, `/min/*.css|js`, `xmlrpc.php`) מחזירות 404 במכוון.
- שלושה דפי ספאם שהוזרקו לאתר הישן (וטרינריה: גלאוקומה, קטרקט, כיבים בקרנית) מופנים לדף הבית עם `noindex`, כדי לא לשמר את התוכן.

## הטבלה המלאה

| כתובת ישנה | סטטוס ב־Wayback | יעד | שיטה |
|---|---|---|---|
| `/` | 200 | `/` | דף הבית |
| `/?p=1` | 301 | `/articles/` | JS ?p= → יעד |
| `/?p=1282` | 301 | `/expertise/radiation/` | JS ?p= → יעד |
| `/?p=1526` | 301 | `/` | JS ?p= → יעד |
| `/?p=1799` | 301 | `/` | JS ?p= → יעד |
| `/?p=1986` | 301 | `/בדיקות-קרינה/` | JS ?p= → יעד |
| `/?p=2168` | 301 | `/מדידות-קרינה/` | JS ?p= → יעד |
| `/?p=2172` | 301 | `/ייעוץ-קרינה/` | JS ?p= → יעד |
| `/?p=2176` | 301 | `/המלצות-בריאות/` | JS ?p= → יעד |
| `/?p=2180` | 301 | `/מומחה-קרינה/` | JS ?p= → יעד |
| `/?p=2213` | 301 | `/about/` | JS ?p= → יעד |
| `/?p=47` | 301 | `/contact/` | JS ?p= → יעד |
| `/?p=621` | 301 | `/תאימות-אלקטרומגנטית/` | JS ?p= → יעד |
| `/.well-known/ai-plugin.json` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/.well-known/assetlinks.json` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/.well-known/dnt-policy.txt` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/.well-known/gpc.json` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/.well-known/nodeinfo` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/.well-known/openid-configuration` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/.well-known/security.txt` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/.well-known/trust.txt` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/about-us` | 200 | `/about/` | דף הפניה (meta refresh + canonical) |
| `/about-us/feed` | 200 | `/about/` | דף הפניה (meta refresh + canonical) |
| `/ads.txt` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/app-ads.txt` | 301 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/atom.xml` | 301 | `/atom.xml` | קובץ קיים |
| `/category/categories` | 200 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/category/categories/feed` | 200 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/comments/feed` | 200 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/contact` | 200 | `/contact/` | דף מעודכן באותה כתובת |
| `/contact/feed` | 200 | `/contact/` | דף הפניה (meta refresh + canonical) |
| `/favicon.ico` | 200 | `/favicon.ico` | קובץ קיים |
| `/feed` | 200 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/feed.xml` | 301 | `/feed.xml` | קובץ קיים |
| `/feeds/all.atom.xml` | 301 | `/feeds/all.atom.xml` | קובץ קיים |
| `/hello-world` | 200 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/hello-world?replytocom=1` | 200 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/hello-world/feed` | 200 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/index.xml` | 301 | `/index.xml` | קובץ קיים |
| `/login/` | 200 | `/` | דף הפניה (meta refresh + canonical) |
| `/login/?redirect_to=https%3A%2F%2Fliranraz.co.il%2Fwp-admin%2F&reauth=1` | 200 | `/` | דף הפניה (meta refresh + canonical) |
| `/lostpassword/` | 200 | `/` | דף הפניה (meta refresh + canonical) |
| `/min/051b7.css` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/min/423f5.js` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/min/49fa8.css` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/min/7ef23.css` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/min/b9289.css` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/min/c59bb.js` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/min/e7bc3.js` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/news` | 200 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/profil` | 301 | `/about/` | דף הפניה (meta refresh + canonical) |
| `/profile` | 200 | `/about/` | דף הפניה (meta refresh + canonical) |
| `/robots.txt` | 200 | `/robots.txt` | קובץ קיים |
| `/site-map` | 200 | `/sitemap/` | דף הפניה (meta refresh + canonical) |
| `/site-map/feed` | 200 | `/sitemap/` | דף הפניה (meta refresh + canonical) |
| `/sitemap-misc.xml` | 200 | `/sitemap-misc.xml` | קובץ קיים |
| `/sitemap-pt-page-2014-07.xml` | 200 | `/sitemap-pt-page-2014-07.xml` | קובץ קיים |
| `/sitemap-pt-page-2017-04.xml` | 200 | `/sitemap-pt-page-2017-04.xml` | קובץ קיים |
| `/sitemap-pt-post-2017-07.xml` | 200 | `/sitemap-pt-post-2017-07.xml` | קובץ קיים |
| `/sitemap-pt-post-2018-11.xml` | 200 | `/sitemap-pt-post-2018-11.xml` | קובץ קיים |
| `/sitemap.xml` | 403 | `/sitemap.xml` | קובץ קיים |
| `/wp-admin/` | 302 | `/` | דף הפניה (meta refresh + canonical) |
| `/wp-comments-post.php` | 405 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/plugins/LayerSlider/static/js/layerslider.kreaturamedia.jquery.js` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/plugins/LayerSlider/static/js/layerslider.kreaturamedia.jquery.js?ver=5.6.10` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/plugins/contact-form-7/includes/css/styles-rtl.css?ver=3.2.1` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/plugins/contact-form-7/includes/css/styles.css?ver=3.2.1` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/plugins/contact-form-7/includes/js/jquery.form.js?ver=3.14` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/plugins/contact-form-7/includes/js/scripts.js?ver=3.2.1` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/plugins/revslider-nulled/admin/assets/images/dummy.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/plugins/sitemap/css/page-list.css?ver=4.1` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/css/base-rtl.css` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/css/layouts/2c-r-fixed.css` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/css/styles/blue-rtl.css` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/css/styles/default-rtl.css` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/images/favicon.ico` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/images/feed-title-white.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/images/form.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/images/rss.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/images/searchsubmit.gif` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/images/thumbnail.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/js/jquery.cycle.min.js` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/js/jquery.validate.min.js` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/js/superfish/hoverIntent.js` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/js/superfish/superfish.js` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/themes/arras_1512/user.css` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2012/08/razor_color_200.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2014/08/contact-2.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2014/08/team22-1.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2017/04/03-1.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2017/04/04.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2017/04/05.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2017/05/AM-40-orange.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2017/07/TEIMUT.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2017/07/top2-1.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/07/550X900-1-1-400x270.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/07/550X900-2-400x270.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/07/550X900-3-400x270.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/07/cropped-550X900-2-180x180.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/07/cropped-550X900-2-192x192.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/07/cropped-550X900-2-32x32.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/16.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/ABOUT.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/BDIKA.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/HEALTH2.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/LIRAN-300x203.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/LIRAN.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/LIRAN70.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/MEDIDAT.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/MUMHE.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/YOETZ.jpg` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-content/uploads/2018/11/logo-footer-light.png` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-includes/js/comment-reply.js?ver=3.4.1` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-includes/js/jquery/jquery.js` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-includes/js/jquery/jquery.js?ver=1.12.4-wp` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-includes/js/jquery/jquery.js?ver=1.7.2` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-includes/js/jquery/ui/jquery.ui.core.min.js?ver=1.8.20` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-includes/js/jquery/ui/jquery.ui.tabs.min.js?ver=1.8.20` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-includes/js/jquery/ui/jquery.ui.widget.min.js?ver=1.8.20` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-includes/wlwmanifest.xml` | 200 | `/feed.xml` | JS ב־404 (פיד) |
| `/wp-json/` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url` | 404 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url&format=xml` | 404 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%91%D7%93%D7%99%D7%A7%D7%95%D7%AA-%D7%A7%D7%A8%D7%99%D7%A0%D7%94%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%91%D7%93%D7%99%D7%A7%D7%95%D7%AA-%D7%A7%D7%A8%D7%99%D7%A0%D7%94%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%94%D7%9E%D7%9C%D7%A6%D7%95%D7%AA-%D7%91%D7%A8%D7%99%D7%90%D7%95%D7%AA%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%94%D7%9E%D7%9C%D7%A6%D7%95%D7%AA-%D7%91%D7%A8%D7%99%D7%90%D7%95%D7%AA%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%99%D7%99%D7%A2%D7%95%D7%A5-%D7%A7%D7%A8%D7%99%D7%A0%D7%94%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%99%D7%99%D7%A2%D7%95%D7%A5-%D7%A7%D7%A8%D7%99%D7%A0%D7%94%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%9E%D7%93%D7%99%D7%93%D7%95%D7%AA-%D7%A7%D7%A8%D7%99%D7%A0%D7%94%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%9E%D7%93%D7%99%D7%93%D7%95%D7%AA-%D7%A7%D7%A8%D7%99%D7%A0%D7%94%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%9E%D7%95%D7%9E%D7%97%D7%94-%D7%A7%D7%A8%D7%99%D7%A0%D7%94%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%9E%D7%95%D7%9E%D7%97%D7%94-%D7%A7%D7%A8%D7%99%D7%A0%D7%94%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%A6%D7%95%D7%A8-%D7%A7%D7%A9%D7%A8%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%A6%D7%95%D7%A8-%D7%A7%D7%A9%D7%A8%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%A7%D7%A8%D7%99%D7%A0%D7%94-%D7%A4%D7%A8%D7%98%D7%99%D7%AA%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%A7%D7%A8%D7%99%D7%A0%D7%94-%D7%A4%D7%A8%D7%98%D7%99%D7%AA%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%A8%D7%90%D7%A9%D7%99-%D7%98%D7%99%D7%A7%D7%A8-%D7%98%D7%A1%D7%98%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%A8%D7%90%D7%A9%D7%99-%D7%98%D7%99%D7%A7%D7%A8-%D7%98%D7%A1%D7%98%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%AA%D7%90%D7%99%D7%9E%D7%95%D7%AA-%D7%90%D7%9C%D7%A7%D7%98%D7%A8%D7%95%D7%9E%D7%92%D7%A0%D7%98%D7%99%D7%AA%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F%D7%AA%D7%90%D7%99%D7%9E%D7%95%D7%AA-%D7%90%D7%9C%D7%A7%D7%98%D7%A8%D7%95%D7%9E%D7%92%D7%A0%D7%98%D7%99%D7%AA%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2Fabout-us%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2Fabout-us%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2Flogin%2F` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fliranraz.co.il%2Flogin%2F&format=xml` | 200 | `/` | JS ב־404 (קובץ וורדפרס) |
| `/xmlrpc.php` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/xmlrpc.php?rsd` | 200 | — | 404 מכוון (קובץ טכני ללא ערך: well-known, ads.txt, min, xmlrpc). מוצג דף 404 עם קישורים |
| `/בדיקות-קרינה/` | 200 | `/בדיקות-קרינה/` | דף מעודכן באותה כתובת |
| `/גלאוקומה-בכלב-ובחתול/` | 301 | `/` | דף הפניה (meta refresh + canonical) |
| `/דף-הבית/feed` | 200 | `/` | דף הפניה (meta refresh + canonical) |
| `/המלצות-בריאות/` | 200 | `/המלצות-בריאות/` | דף מעודכן באותה כתובת |
| `/הצוות/` | 301 | `/about/` | דף הפניה (meta refresh + canonical) |
| `/ייעוץ-קרינה/` | 200 | `/ייעוץ-קרינה/` | דף מעודכן באותה כתובת |
| `/כיצד-מגיעים/` | 200 | `/contact/` | דף הפניה (meta refresh + canonical) |
| `/לקוחות-מדברים/` | 301 | `/about/` | דף הפניה (meta refresh + canonical) |
| `/מאמרים/` | 301 | `/articles/` | דף הפניה (meta refresh + canonical) |
| `/מדידות-קרינה/` | 200 | `/מדידות-קרינה/` | דף מעודכן באותה כתובת |
| `/מומחה-קרינה/` | 200 | `/מומחה-קרינה/` | דף מעודכן באותה כתובת |
| `/מפת-אתר/` | 200 | `/sitemap/` | דף הפניה (meta refresh + canonical) |
| `/ניתוח_קטרקט_בכלב/` | 301 | `/` | דף הפניה (meta refresh + canonical) |
| `/פתרונות-מתקדמים-לכיבים-קשים-בקרנית/` | 301 | `/` | דף הפניה (meta refresh + canonical) |
| `/צור-קשר/` | 200 | `/contact/` | דף הפניה (meta refresh + canonical) |
| `/קרינה-פרטית/` | 200 | `/expertise/radiation/` | דף הפניה (meta refresh + canonical) |
| `/ראשי-טיקר-טסט/` | 200 | `/` | דף הפניה (meta refresh + canonical) |
| `/ראשי-טיקר-טסט/צור-קשר/` | 301 | `/contact/` | דף הפניה (meta refresh + canonical) |
| `/שאלות-ותשובות/` | 301 | `/מומחה-קרינה/` | דף הפניה (meta refresh + canonical) |
| `/תאימות-אלקטרומגנטית/` | 200 | `/תאימות-אלקטרומגנטית/` | דף מעודכן באותה כתובת |