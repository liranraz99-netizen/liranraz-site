# -*- coding: utf-8 -*-
"""English pages (main pages for an international audience)."""
from media_items import MEDIA, PROFILES, PRESENTATIONS


def EN(c):
    page, E, icon, SRC = c["page"], c["E"], c["icon"], c["SRC"]
    EXP, PERSON_ID, DOMAIN, canon = c["EXPERTISE"], c["PERSON_ID"], c["DOMAIN"], c["canon"]

    def src(key, label):
        return f'<a href="{SRC[key]}" rel="noopener">{E(label)}</a>'

    def cta(title="Discuss a project or an expert opinion", text="Write or call our office in Petah Tikva, Israel. We work in Hebrew and English."):
        return f'''<section class="section dark"><div class="wrap split"><div><h2>{title}</h2><p class="lead">{text}</p></div>
<div><div class="cta"><a class="btn primary" href="/en/contact/">Contact form</a><a class="btn ghost" href="tel:{c['PHONE_TEL']}">+972-3-6022210</a></div></div></div></section>'''

    # HOME
    media_teaser = "".join(f'<li class="card"><a href="/en/media/"><p class="tag">{E(m["outlet_en"])}</p><h3>{E(m["title_en"])}</h3><p class="meta">{E(m["date_en"])}</p></a></li>' for m in MEDIA[:3])
    body = f'''<section class="hero">{c["field_svg"]()}
<div class="wrap hero-in"><div>
<p class="eyebrow">Doctorate (2026), Natural and Environmental Sciences · CEO, Razore Engineering &amp; Vital-Harari group</p>
<h1>Dr. Liran Raz</h1>
<p class="lead">Environmental scientist and engineer advising developers, public authorities and courts in Israel on non-ionizing radiation (EMF), noise and acoustics, green building and environmental compliance. The goal is simple: projects that get built, and places that are good to live and work in.</p>
<div class="cta"><a class="btn primary" href="/en/contact/">Get in touch</a><a class="btn ghost" href="/en/expertise/">Areas of expertise</a></div>
</div>
<figure class="portrait"><img src="/assets/img/liran-410.webp" srcset="/assets/img/liran-280.webp 280w, /assets/img/liran-410.webp 410w" sizes="(max-width: 820px) 300px, 380px" width="410" height="512" alt="Dr. Liran Raz" fetchpriority="high"></figure>
</div></section>
<section class="section"><div class="wrap"><ul class="facts" role="list">
<li><strong>Doctorate (2026), Natural and Environmental Sciences</strong><span>Doctoral research on exposure to extremely low frequency (ELF) magnetic fields</span></li>
<li><strong>ELF and RF permits</strong><span>Israeli Ministry of Environmental Protection, nos. 3000-01-4 and 3000-02-5</span></li>
<li><strong>{len(c["PUBS"])} peer-reviewed papers</strong><span>Sustainability (MDPI), 2022 to 2026</span></li>
<li><strong>{len(c["arts"])} professional articles</strong><span>In Hebrew, on EMF, noise, green building and the environment</span></li>
</ul></div></section>
<section class="section alt"><div class="wrap split"><div>
<p class="eyebrow">Approach</p><h2>Scientific knowledge turned into decisions on site</h2>
<p>Dr. Liran Raz has spent many years where development meets the environment. He founded Razore Engineering &amp; Consulting in the early 2000s and has helped many developers deliver residential, office, public and infrastructure projects while protecting the environment, health, quality of life and sustainability.</p>
<p>Teaching is a large part of his work. He served as a lecturer and senior instructor in the Ministry of Environmental Protection's training course for radiation surveyors, developed the school programme "Living in peace with technology", and lectures to environmental and safety officers and engineers.</p>
<p><a href="/en/about/">Full biography</a></p></div>
<div class="box note"><h3>Working principles</h3><ul class="checks"><li>Measurements that follow official procedures and can be reproduced</li><li>Plain language for developers, planning committees and judges</li><li>Engineering solutions that can actually be built</li><li>Current regulation, with a source for every claim</li></ul></div>
</div></section>
<section class="section"><div class="wrap"><p class="eyebrow">Expertise</p><h2>Eight disciplines, one team</h2>{c["cards_expertise"]("en")}</div></section>
<section class="section alt"><div class="wrap"><p class="eyebrow">Research</p><h2>Recent publications</h2>{c["pub_list"]("en", short=True)}<p><a class="btn line" href="/en/research/">All research</a></p></div></section>
<section class="section"><div class="wrap"><p class="eyebrow">Media</p><h2>Interviews and press</h2><ul class="grid g3" role="list">{media_teaser}</ul></div></section>
{cta()}'''
    ld = [c["person_ld"]("en"), c["org_ld"](), {"@type": "ProfilePage", "url": canon("/en/"), "name": "Dr. Liran Raz", "inLanguage": "en", "mainEntity": {"@id": PERSON_ID}, "dateModified": c["TODAY"]}]
    page("/en/", "en", "Dr. Liran Raz | Environmental scientist, EMF and acoustics expert, Israel",
         "Dr. Liran Raz, doctorate (2026) in natural and environmental sciences, CEO of Razore Engineering & Consulting, Israel: expert in non-ionizing radiation (ELF/RF), acoustics, green building SI 5281, energy rating and environmental surveys.",
         body, alt="/", ld=ld, og_type="profile")

    # ABOUT
    body = f'''<header class="phead"><div class="wrap split"><div><p class="eyebrow">About</p><h1>Dr. Liran Raz</h1>
<p class="lead">Doctorate (2026) in natural and environmental sciences, engineer and entrepreneur. CEO of Razore Engineering &amp; Consulting Ltd. and the Vital-Harari group.</p></div>
<figure class="portrait"><img src="/assets/img/liran-410.webp" width="410" height="512" alt="Dr. Liran Raz"></figure></div></header>
<section class="section"><div class="wrap narrow prose">
<h2>Summary</h2>
<p>Dr. Liran Raz (full name Liran Shmuel Yair Raz Steinkrycer) holds a doctorate in natural and environmental sciences, awarded in 2026 after 14 years of in-depth research in environment and sustainability. His doctoral research, carried out at the University of Haifa's Department of Natural Resources and Environmental Management, dealt with exposure to extremely low frequency (ELF) magnetic fields, and in particular with the gap between measured and perceived exposure.</p>
<p>He began his career in the Israeli Air Force technological reserve programme, moved on to RF and microwave engineering in industry, and founded Razore Engineering &amp; Consulting in the early 2000s. Today he leads Razore and the Vital-Harari group, which bring together consulting in EMF, acoustics, green building, energy rating, microclimate, hydrology and environmental planning.</p>
<h2>Education and knowledge sharing</h2>
<p>He served as lecturer and senior instructor in the Ministry of Environmental Protection's radiation surveyor course, co-developed an engineers' training programme in radiation measurement with the Ministry, and created "Living in peace with technology", an educational programme for schools.</p>
<h2>Education</h2>
<ul class="tl" role="list"><li><span class="yr">2026</span>Doctorate, natural and environmental sciences. Doctoral research at the University of Haifa, Department of Natural Resources and Environmental Management, on exposure to ELF magnetic fields.</li>
<li><span class="yr">2011</span>MBA, Ariel University Center.</li><li><span class="yr">2009</span>B.Sc. Industrial Engineering and Management, Ariel University Center.</li>
<li><span class="yr">1997</span>Practical engineer, electronics and computers, Hermelin College of Engineering, Netanya.</li></ul>
<h2>Career</h2>
<ul class="tl" role="list"><li><span class="yr">Today</span>CEO, Razore Engineering &amp; Consulting Ltd. and the Vital-Harari group.</li>
<li><span class="yr">2007 to 2022</span>VP Engineering, Razorr Lifesaver Radiation Solutions.</li>
<li><span class="yr">2002 to 2007</span>RF and microwave applications engineer, Levanon &amp; Kogan.</li>
<li><span class="yr">2000 to 2002</span>R&amp;D, Orziv.</li><li><span class="yr">1997 to 2000</span>Technician, Israeli Air Force.</li></ul>
<p class="fnote">Dates as listed on {src("orcid", "ORCID")}.</p>
<h2>Permits and training</h2>
<ul><li>Ministry of Environmental Protection measurement permit, ELF (power frequency), no. 3000-01-4.</li><li>Ministry of Environmental Protection measurement permit, RF, no. 3000-02-5.</li><li>RF safety course, Soreq Nuclear Research Center.</li></ul>
<h2>Research profiles</h2>
<ul><li>{src("orcid", "ORCID 0000-0003-3894-1781")}</li><li>{src("cris", "University of Haifa research profile")}</li><li>{src("sciprofiles", "SciProfiles")}</li><li><a href="https://www.scilit.com/scholars/20361965" rel="noopener">Scilit</a></li></ul>
</div></section>{cta()}'''
    page("/en/about/", "en", "About Dr. Liran Raz: biography, education and career",
         "Biography of Dr. Liran Raz, doctorate (2026) in natural and environmental sciences, CEO of Razore Engineering & Consulting: education, career, measurement permits and research profiles.",
         body, alt="/about/", ld=[c["person_ld"]("en"), {"@type": "ProfilePage", "url": canon("/en/about/"), "mainEntity": {"@id": PERSON_ID}, "inLanguage": "en"}],
         crumbs=[("/en/", "Home"), ("/en/about/", "About")], og_type="profile")

    # EXPERTISE
    secs = ""
    for x in EXP:
        secs += f'''<section class="cat-block box" id="{x["slug"]}" aria-labelledby="h-{x["slug"]}">{icon(x["icon"], "ic lg")}<h2 id="h-{x["slug"]}">{E(x["en_name"])}</h2><p>{E(x["en_short"])}</p><p>{E(x["en_lead"])}</p><p><a href="/expertise/{x["slug"]}/" hreflang="he" lang="he">לדף המלא בעברית</a></p></section>'''
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">Expertise</p><h1>Areas of expertise</h1><p class="lead">Each of these disciplines affects the building permit, occupancy and everyday life in a building. In Israel, Razore and the Vital-Harari group cover all of them in one team.</p></div></header>
<section class="section"><div class="wrap narrow">{secs}</div></section>{cta()}'''
    page("/en/expertise/", "en", "Expertise: EMF, acoustics, green building and environment",
         "Non-ionizing radiation (ELF/RF), acoustics and noise, green building SI 5281, energy rating SI 5282, microclimate, runoff, environmental appendices and infrastructure consulting in Israel.",
         body, alt="/expertise/", crumbs=[("/en/", "Home"), ("/en/expertise/", "Expertise")])

    # EXPERT WITNESS
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">Expert witness</p><h1>Expert opinions on EMF, noise and the environment</h1>
<p class="lead">When a dispute reaches a court, an appeals board or a public authority, you need an expert who measured, who can explain what the numbers mean, and who will stand behind them under cross-examination.</p></div></header>
<section class="section"><div class="wrap split"><div class="prose"><h2>Subjects</h2><ul>
<li>Magnetic fields from transformer rooms, switchboards, power lines and substations</li><li>RF from broadcast sites, cellular antennas and wireless equipment</li>
<li>Noise from mechanical systems, businesses and transport; sound insulation between dwellings</li><li>Green building and energy-rating compliance</li><li>Environmental appendices, runoff and microclimate in planning procedures</li><li>Peer review of the opposing party's reports and measurements</li></ul>
<p>Opinions are prepared for courts, local authorities, the Ministry of Defense and private clients, in Hebrew, with English summaries on request.</p></div>
<div class="box note"><h2>How I work</h2><ol><li>An initial call and document review. I say early whether I can help.</li><li>Defining one clear professional question.</li><li>Measurement under Ministry of Environmental Protection procedures and the relevant standard.</li><li>A clear report: facts, method, findings and conclusion, with sources.</li><li>Testimony and clarification questions when needed.</li></ol></div></div></section>
{cta("Need an expert opinion?", "Briefly describe the case and the deadlines, and we will get back to you.")}'''
    page("/en/expert-witness/", "en", "Expert witness: EMF, noise and environmental opinions (Israel)",
         "Dr. Liran Raz prepares expert opinions for Israeli courts, authorities and private clients on non-ionizing radiation, noise and acoustics, and environmental compliance. Licensed ELF and RF surveyor.",
         body, alt="/expert-witness/", crumbs=[("/en/", "Home"), ("/en/expert-witness/", "Expert witness")])

    # RESEARCH
    reports = "".join(f'<li><a href="{r["url"]}" rel="noopener">{E(r["en"])}</a>, {E(r["pub_en"])}, {E(r["date_en"])} (Hebrew)</li>' for r in c["PUBLIC_REPORTS"])
    pres = "".join(f'<li><a href="{p["url"]}" rel="noopener">{E(p["title_en"])}</a>, {E(p["date_en"])}. {E(p["sum_en"])}</li>' for p in PRESENTATIONS)
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">Research</p><h1>Research and publications</h1>
<p class="lead">How does exposure to electromagnetic fields look in real life, in the office, on the train and in the neighbourhood, and how does it relate to how people feel and to their quality of life?</p></div></header>
<section class="section"><div class="wrap narrow"><h2>Peer-reviewed papers</h2>{c["pub_list"]("en")}</div></section>
<section class="section alt"><div class="wrap narrow prose">
<h2>Doctorate</h2>
<p>Doctorate (2026), natural and environmental sciences, awarded after 14 years of in-depth research in environment and sustainability. The doctoral research dealt with exposure to extremely low frequency (ELF) magnetic fields.</p>
<h2>University of Haifa research thesis (2017)</h2>
<p><a href="https://books.google.com/books/about/Elf_MF_Exposure_Actual_and_Perceived_and.html?id=dcfO0QEACAAJ" rel="noopener">ELF-MF Exposure, Actual and Perceived, and Non-Specific Health Symptoms Among Employees in a Large Office Building in Tel Aviv, Israel</a>. University of Haifa, Department of Natural Resources and Environmental Management, 2017.</p>
<h2>Conference presentations</h2><ul>{pres}</ul>
<h2>Published measurement reports</h2><ul>{reports}</ul>
<h2>Profiles</h2><ul><li>{src("orcid", "ORCID 0000-0003-3894-1781")}</li><li>{src("cris", "University of Haifa")}</li><li>{src("sciprofiles", "SciProfiles")}</li></ul>
</div></section>{cta("Research collaboration", "Researchers and institutions interested in field measurements or joint studies are welcome to get in touch.")}'''
    page("/en/research/", "en", "Research: ELF magnetic fields, exposure and well-being",
         "Peer-reviewed research by Dr. Liran Raz in Sustainability (MDPI) on ELF magnetic field exposure in offices and electric rail, and on urban well-being; University of Haifa thesis and public reports.",
         body, alt="/research/", ld=c["pub_ld"]() + [c["person_ld"]("en")], crumbs=[("/en/", "Home"), ("/en/research/", "Research")])

    # MEDIA
    items = ""
    for m in MEDIA:
        thumb = f'<a class="thumb" href="{m["url"]}" rel="noopener" aria-label="Watch on YouTube: {E(m["title_en"])}"><img src="{m["thumb"]}" width="480" height="270" alt="" loading="lazy"><span class="play">{icon("play")}</span></a>' if m.get("thumb") else f'<span>{icon("doc", "ic lg mic")}</span>'
        u2 = f' · <a href="{m["url2"]}" rel="noopener">{E(m["url2_en"])}</a>' if m.get("url2") else ""
        items += f'<li class="mitem">{thumb}<div><p class="meta">{E(m["outlet_en"])} · <time datetime="{m["date"]}">{E(m["date_en"])}</time></p><h3>{E(m["title_en"])}</h3><p>{E(m["sum_en"])}</p><p><a href="{m["url"]}" rel="noopener" hreflang="he">Original (Hebrew)</a>{u2}</p></div></li>'
    profs = "".join(f'<li><a href="{p["url"]}" rel="noopener">{E(p["title_en"])}</a>, {E(p["outlet"])}, {E(p["date_en"])}</li>' for p in PROFILES)
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">Media</p><h1>Media, lectures and conferences</h1><p class="lead">Interviews and reports featuring Dr. Liran Raz. Every item was checked against the original, and each links to the source (in Hebrew).</p></div></header>
<section class="section"><div class="wrap narrow"><h2>Interviews and reports</h2><ul class="mlist" role="list">{items}</ul>
<p class="fnote">Summaries are ours. The reports themselves reflect the views of their authors and outlets.</p></div></section>
<section class="section alt"><div class="wrap narrow prose"><h2>Teaching and lectures</h2><ul><li>Lecturer and senior instructor, Ministry of Environmental Protection radiation surveyor course.</li><li>Co-developer of an engineers' radiation-measurement programme with the Ministry.</li><li>"Living in peace with technology", a school programme on sensible use of technology.</li><li>Lectures for environmental and safety officers, engineers and design teams.</li></ul>
<h2>Conferences</h2><ul>{pres}</ul><h2>Profiles</h2><ul>{profs}</ul></div></section>'''
    page("/en/media/", "en", "Dr. Liran Raz in the media: interviews and lectures",
         "Interviews, press reports, lectures and conference talks featuring Dr. Liran Raz, EMF, acoustics and green-building expert in Israel.",
         body, alt="/media/", crumbs=[("/en/", "Home"), ("/en/media/", "Media")])

    # CONTACT
    body = f'''<header class="phead"><div class="wrap"><p class="eyebrow">Contact</p><h1>Contact</h1><p class="lead">For projects, expert opinions, lectures and interviews. Enquiries go to the Razore Engineering &amp; Consulting office.</p></div></header>
<section class="section"><div class="wrap cgrid"><div><h2>Office</h2><ul class="clist" role="list">
<li>{icon("phone")}<div><strong>Phone</strong><br><a href="tel:{c["PHONE_TEL"]}">+972-3-6022210</a></div></li>
<li>{icon("mail")}<div><strong>Email</strong><br><a href="mailto:{c["EMAIL"]}">{c["EMAIL"]}</a></div></li>
<li>{icon("pin")}<div><strong>Address</strong><br>{c["ADDRESS_EN"]}</div></li></ul>
<p><a href="{SRC["razore"]}" rel="noopener">Razore Engineering website</a> · <a href="{SRC["vital"]}" rel="noopener">Vital-Harari group website</a></p></div>
<div><h2>Enquiry form</h2>{c["contact_form"]("en")}</div></div></section>'''
    page("/en/contact/", "en", "Contact Dr. Liran Raz", "Contact Dr. Liran Raz and Razore Engineering & Consulting: +972-3-6022210, info@razore.co.il, 61 Jabotinsky St., BSR City C, 23rd floor, Petah Tikva, Israel.",
         body, alt="/contact/", ld={"@type": "ContactPage", "url": canon("/en/contact/"), "mainEntity": c["org_ld"]()}, crumbs=[("/en/", "Home"), ("/en/contact/", "Contact")])

    # LEGAL
    body = f'''<header class="phead"><div class="wrap"><h1>Privacy policy</h1><p class="lead">Updated 11 December 2026</p></div></header>
<section class="section"><div class="wrap narrow prose">
<p>This summary explains what information liranraz.co.il collects. The binding version is <a href="/privacy/" hreflang="he">the Hebrew policy</a>, written under Israel's Protection of Privacy Law, 5741-1981, as amended by Amendment 13.</p>
<h2>Controller</h2><p>Razore Engineering &amp; Consulting Ltd., {c["ADDRESS_EN"]}. Email <a href="mailto:{c["EMAIL"]}">{c["EMAIL"]}</a>.</p>
<h2>Browsing</h2><p>No cookies, analytics, pixels or third-party trackers, and no external fonts, videos or scripts. The host, GitHub Pages, logs technical data such as IP addresses for security, under {src("github_privacy", "GitHub's privacy statement")}.</p>
<h2>Contact form</h2><p>We receive your name, email, optional phone, topic and message, and use them only to reply. The form is relayed by email through {src("formsubmit", "FormSubmit")}, whose servers are outside Israel. We do not sell or share the data for marketing.</p>
<h2>Your rights</h2><p>You may request access to, correction of or deletion of your data by writing to us. You may also contact Israel's Privacy Protection Authority.</p></div></section>'''
    page("/en/privacy/", "en", "Privacy policy", "Privacy policy of liranraz.co.il: no cookies or tracking; contact form relayed by FormSubmit; your rights under Israeli privacy law.", body, alt="/privacy/", crumbs=[("/en/", "Home"), ("/en/privacy/", "Privacy")])

    body = f'''<header class="phead"><div class="wrap"><h1>Accessibility statement</h1><p class="lead">Updated 11 December 2026</p></div></header>
<section class="section"><div class="wrap narrow prose">
<p>This site is designed to meet Israeli Standard SI 5568, based on {src("wcag21", "WCAG 2.1")} level AA, under the Equal Rights for Persons with Disabilities (Service Accessibility Adjustments) Regulations, 2013. The full statement is available <a href="/accessibility/" hreflang="he">in Hebrew</a>.</p>
<ul><li>Semantic headings and landmarks, and a "skip to content" link</li><li>Full keyboard navigation with a visible focus indicator</li><li>AA colour contrast and text that scales to 200%</li><li>Labelled form fields with announced error messages</li><li>Language and direction set on every page; respects reduced-motion settings</li></ul>
<h2>Known limitations</h2><p>Some links lead to third-party sites and PDF documents that may not be fully accessible.</p>
<h2>Contact the accessibility coordinator</h2><p>Phone <a href="tel:{c["PHONE_TEL"]}">+972-3-6022210</a>, email <a href="mailto:{c["EMAIL"]}">{c["EMAIL"]}</a>.</p></div></section>'''
    page("/en/accessibility/", "en", "Accessibility statement", "Accessibility statement for liranraz.co.il: SI 5568 and WCAG 2.1 AA, known limitations and how to contact us.", body, alt="/accessibility/", crumbs=[("/en/", "Home"), ("/en/accessibility/", "Accessibility")])

    body = f'''<header class="phead"><div class="wrap"><h1>Terms of use</h1><p class="lead">Updated 11 December 2026</p></div></header>
<section class="section"><div class="wrap narrow prose">
<p>liranraz.co.il is operated by Razore Engineering &amp; Consulting Ltd. The content is general information only and is not engineering, legal or medical advice. Regulations change; always check the current official text before deciding. Short quotations are welcome with credit and a link; any other use requires written permission. Israeli law applies, and the competent courts of the Tel Aviv district have exclusive jurisdiction. The binding version is <a href="/terms/" hreflang="he">the Hebrew text</a>.</p></div></section>'''
    page("/en/terms/", "en", "Terms of use", "Terms of use for liranraz.co.il.", body, alt="/terms/", crumbs=[("/en/", "Home"), ("/en/terms/", "Terms")])
