# -*- coding: utf-8 -*-
"""Load and convert Dr. Liran Raz's signed articles from the shared workspace."""
import re, html, pathlib

WS = pathlib.Path("/home/user/workspace")

PUBLISH_CAT = {"01": "energy", "02": "acoustics", "03": "radiation", "04": "microclimate", "05": "hydrology",
               "06": "energy", "07": "green", "08": "energy", "09": "acoustics"}
WP_SHORT = {"01": "8", "02": "a", "03": "c", "04": "e", "05": "g", "06": "i", "07": "k", "08": "m", "09": "o"}
SUBSTACK = {"01": "5282", "02": "42d", "03": "838", "04": "ec3", "05": "956", "06": "a9c", "07": "5281-4", "08": "1045", "09": "559"}
MEDIUM = {"01": "https://medium.com/p/7929790e6b82"}
S2_CAT = {}
for n in range(10, 40):
    S2_CAT[n] = "radiation" if n in (10, 11, 12, 27, 33) else \
        "acoustics" if n in (13, 14, 15, 16, 17, 26, 31, 32) else \
        "energy" if n in (18, 19, 20, 22, 29, 30, 37) else \
        "green" if n in (21, 28) else \
        "microclimate" if n in (23, 36) else \
        "hydrology" if n in (24, 35) else "environmental"
ACADEMY_CAT = {
    "acoustics": "acoustics", "acoustics-advanced": "acoustics", "energy-rating": "energy", "energy-simulation": "energy",
    "energy-survey": "energy", "renewable-energy": "energy", "environmental": "environmental", "environmental-licensing": "environmental",
    "green-building": "green", "green-building-advanced": "green", "green-building-inspector": "green", "sustainability-esg": "green",
    "hydrology": "hydrology", "microclimate": "microclimate", "radiation": "radiation", "radiation-advanced": "radiation",
}

COURSE_RE = re.compile(r'אקדמיית|שעות אקדמיות|בקורס|הקורס|לקורס|הלומדים|הלומד ')
EXCLUDE_COURSES = {'capstone-project', 'internship'}
URL_RE = re.compile(r'https?://[^\s)<>\]]+')


URL_FIX = {
    "https://www.gov.il/BlobFolder/generalpage/non_ionizing_radiation/ar/radiation_non_ionizing_nonionic_radiation_law_2006.pdf":
    "https://he.wikisource.org/wiki/%D7%97%D7%95%D7%A7_%D7%94%D7%A7%D7%A8%D7%99%D7%A0%D7%94_%D7%94%D7%91%D7%9C%D7%AA%D7%99_%D7%9E%D7%99%D7%99%D7%A0%D7%A0%D7%AA",
}


def inline(t):
    """Escape and convert inline markdown (links, bold, bare URLs)."""
    for a, b in URL_FIX.items():
        t = t.replace(a, b)
    t = t.replace("https://liranraz99-netizen.github.io/razore-vital-harari/", "https://vital-harari.co.il/")
    out, pos = [], 0
    for m in re.finditer(r'\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)|\*\*([^*]+)\*\*|(https?://[^\s)<>]+)', t):
        out.append(html.escape(t[pos:m.start()], quote=False))
        if m.group(1):
            out.append(f'<a href="{html.escape(m.group(2))}" rel="noopener">{html.escape(m.group(1), quote=False)}</a>')
        elif m.group(3):
            out.append(f'<strong>{html.escape(m.group(3), quote=False)}</strong>')
        else:
            u = m.group(4).rstrip('.,;')
            tail = m.group(4)[len(u):]
            host = re.sub(r'^https?://(www\.)?', '', u).split('/')[0]
            out.append(f'<a href="{html.escape(u)}" rel="noopener">{html.escape(host)}</a>{html.escape(tail)}')
        pos = m.end()
    out.append(html.escape(t[pos:], quote=False))
    return ''.join(out)


def blocks_to_html(blocks):
    """blocks: list of (kind, payload). kind in h2,h3,p,ul,ol"""
    o = []
    for k, v in blocks:
        if k in ("h2", "h3"):
            o.append(f'<{k}>{inline(v)}</{k}>')
        elif k == "p":
            o.append(f'<p>{inline(v)}</p>')
        elif k in ("ul", "ol"):
            o.append(f'<{k}>' + ''.join(f'<li>{inline(i)}</li>' for i in v) + f'</{k}>')
    return '\n'.join(o)


def md_blocks(text):
    lines = text.split('\n')
    blocks, para, lst, lk = [], [], [], None

    def flush():
        nonlocal para, lst, lk
        if para:
            blocks.append(("p", ' '.join(para).strip())); para = []
        if lst:
            blocks.append((lk, lst)); lst = []; lk = None
    for raw in lines:
        l = raw.strip()
        if not l:
            if para:
                blocks.append(("p", ' '.join(para).strip())); para = []
            continue
        if l.startswith('### '):
            flush(); blocks.append(("h3", l[4:].strip())); continue
        if l.startswith('## '):
            flush(); blocks.append(("h2", l[3:].strip())); continue
        if l.startswith('# '):
            flush(); continue
        m = re.match(r'^(?:[-*•])\s+(.*)', l)
        if m:
            if para: blocks.append(("p", ' '.join(para))); para = []
            if lk not in (None, "ul"):
                blocks.append((lk, lst)); lst = []
            lk = "ul"; lst.append(m.group(1)); continue
        m = re.match(r'^(\d+)[.)]\s+(.*)', l)
        if m:
            if para: blocks.append(("p", ' '.join(para))); para = []
            if lk not in (None, "ol"):
                blocks.append((lk, lst)); lst = []
            lk = "ol"; lst.append(m.group(2)); continue
        if lst:
            blocks.append((lk, lst)); lst = []; lk = None
        para.append(l)
    flush()
    return blocks


def plain_blocks(text):
    """Series-2 plain text: short lines without final punctuation become h2."""
    blocks = md_blocks(text)
    out = []
    for i, (k, v) in enumerate(blocks):
        if k == "p" and len(v) < 75 and not re.search(r'[.:?!,;)״"]$', v) and i + 1 < len(blocks):
            out.append(("h2", v))
        else:
            out.append((k, v))
    return out


def strip_bad(blocks):
    """Remove academy promos, contact lines and signatures; articles get a uniform footer instead."""
    out = []
    for k, v in blocks:
        if k == "p":
            if re.search(r'^(לשאלות|לתיאום|ד״ר לירן רז, |\*\*ד״ר לירן רז|ד"ר לירן רז,|לקריאה נוספת)', v):
                continue
            if COURSE_RE.search(v):
                sents = re.split(r'(?<=[.!?])\s+', v)
                sents = [s for s in sents if not COURSE_RE.search(s)]
                v = ' '.join(sents).strip()
                if not v:
                    continue
            if re.search(r'054-?9755777', v):
                continue
        if k in ("ul", "ol"):
            v = [i for i in v if not COURSE_RE.search(i)]
            if not v:
                continue
        out.append((k, v))
    return out


def drop_section(blocks, titles):
    out, skip = [], False
    for k, v in blocks:
        if k == "h2":
            skip = any(v.strip().startswith(t) for t in titles)
        if not skip:
            out.append((k, v))
    return out


def first_text(blocks, n=155):
    for k, v in blocks:
        if k == "p" and len(v) > 60:
            t = re.sub(r'\[([^\]]+)\]\((?:[^()]|\([^()]*\))+\)', r'\1', v)
            t = re.sub(r'\*\*', '', t)
            t = re.sub(r'\s*\([^)]*https?://[^)]*\)', '', t)
            if len(t) <= n:
                return t
            cut = t[:n].rsplit(' ', 1)[0]
            return cut.rstrip(',.;:') + '…'
    return ""


def words(blocks):
    c = 0
    for k, v in blocks:
        if isinstance(v, list):
            c += sum(len(i.split()) for i in v)
        else:
            c += len(v.split())
    return c


def norm_quotes(t):
    # Hebrew geresh/gershayim inside words
    t = re.sub(r'(?<=[\u05d0-\u05ea])"(?=[\u05d0-\u05ea])', '״', t)
    t = re.sub(r"(?<=[\u05d0-\u05ea])'(?=[\u05d0-\u05ea\s])", '׳', t)
    t = t.replace('—', ',').replace('–', '-')
    return t


def load_all():
    arts = []
    # 1. published series 01-09
    for f in sorted((WS / "articles/publish").glob("0*.md")):
        raw = f.read_text(encoding="utf-8")
        num = f.name[:2]
        seo_t = re.search(r'כותרת SEO:\s*(.+)', raw)
        seo_d = re.search(r'תיאור מטא:\s*(.+)', raw)
        body = re.sub(r'<!--.*?-->', '', raw, flags=re.S)
        body = body.replace('<div dir="rtl">', '').replace('</div>', '')
        title = re.search(r'^# (.+)$', body, re.M).group(1).strip()
        body = re.sub(r'^\*\*מאת[^\n]*\*\*\s*$', '', body, flags=re.M)
        parts = body.rsplit('\n---\n', 1)
        body = parts[0]
        blocks = strip_bad(drop_section(md_blocks(norm_quotes(body)), ["לבדיקה"]))
        also = [("WordPress", f"https://wp.me/phz79n-{WP_SHORT[num]}"),
                ("Substack", f"https://razoreengineering.substack.com/p/{SUBSTACK[num]}")]
        if num in MEDIUM:
            also.append(("Medium", MEDIUM[num]))
        arts.append(dict(slug=f.stem, title=norm_quotes(title), seo_title=norm_quotes(seo_t.group(1).strip()) if seo_t else None,
                         desc=norm_quotes(seo_d.group(1).strip()) if seo_d else first_text(blocks), cat=PUBLISH_CAT[num],
                         date="2026-12-08", blocks=blocks, also=also, series="publish", order=int(num)))
    # 2. series 2 (10-39)
    idx = (WS / "articles/series2/index.md").read_text(encoding="utf-8")
    fnames = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\| (\d+) \|.*`([\w-]+)\.txt`', idx, re.M)}
    raw = (WS / "articles/series2/all_articles.md").read_text(encoding="utf-8")
    raw = raw.replace('<div dir="rtl">', '').replace('</div>', '')
    chunks = re.split(r'\n(?=## )', raw)
    n = 10
    for ch in chunks:
        if not ch.startswith('## '):
            continue
        title = ch.split('\n', 1)[0][3:].strip()
        rest = ch.split('\n', 1)[1]
        meta = re.search(r'^META:\s*(.+)$', rest, re.M)
        rest = re.sub(r'^META:.*$', '', rest, flags=re.M)
        rest = re.sub(r'^מאת [^\n]*$', '', rest, flags=re.M)
        rest = re.sub(r'\n---\s*\nד״ר לירן רז[^\n]*', '', rest)
        rest = rest.replace('\n---', '')
        # sources section: "• name: url" -> markdown links
        rest = re.sub(r'^•\s*([^:\n]+):\s*(https?://\S+)\s*$', r'- [\1](\2)', rest, flags=re.M)
        blocks = strip_bad(plain_blocks(norm_quotes(rest)))
        # sources heading "מקורות" detection already by plain rule
        arts.append(dict(slug=fnames.get(n, f"article-{n}"), title=norm_quotes(title), seo_title=None,
                         desc=norm_quotes(meta.group(1).strip()) if meta else first_text(blocks), cat=S2_CAT[n],
                         date="2026-12-11", blocks=blocks, also=[], series="series2", order=n))
        n += 1
    # 3. academy articles
    for f in sorted((WS / "academy/articles").glob("*/*.md")):
        course = f.parent.name
        if course in EXCLUDE_COURSES:
            continue
        raw = f.read_text(encoding="utf-8")
        m = re.search(r'^# (.+)$', raw, re.M)
        if not m:
            continue
        title = m.group(1).strip()
        blocks = strip_bad(md_blocks(norm_quotes(raw)))
        arts.append(dict(slug=f"{course}-{f.stem}", title=norm_quotes(title), seo_title=None, desc=first_text(blocks),
                         cat=ACADEMY_CAT.get(course, "practice"), date="2026-12-11", blocks=blocks, also=[],
                         series="academy", order=100))
    for a in arts:
        a["html"] = blocks_to_html(a["blocks"])
        a["words"] = words(a["blocks"])
        a["minutes"] = max(2, round(a["words"] / 200))
    return arts


if __name__ == "__main__":
    a = load_all()
    print(len(a))
    from collections import Counter
    print(Counter(x["cat"] for x in a))
    for x in a[:3] + a[9:11] + a[40:42]:
        print(x["slug"], "|", x["title"], "|", x["desc"][:80], x["words"])
