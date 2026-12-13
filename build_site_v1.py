#!/usr/bin/env python3
"""Builds the static Vercel site (site/index.html) from ny_itinerary.tex.
Usage: python3 build_site.py            (PNR booking references hidden)
       SHOW_PNR=1 python3 build_site.py (PNRs shown -- only for a private deployment)"""
import re, os, html, pathlib
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'ny_itinerary.tex'
OUT = HERE / 'site'
SHOW_PNR = os.environ.get('SHOW_PNR') == '1'

# ---------- tiny LaTeX -> HTML inline converter ----------
def grp(s, i):
    assert s[i] == '{', s[i:i+30]
    d = 0; j = i
    while j < len(s):
        if s[j] == '\\': j += 2; continue
        if s[j] == '{': d += 1
        elif s[j] == '}':
            d -= 1
            if d == 0: return s[i+1:j], j+1
        j += 1
    raise ValueError('unbalanced: ' + s[i:i+40])

SIMPLE = {'textperiodcentered': '·', 'textquotesingle': "'", 'texteuro': '€', 'textendash': '–',
          'textemdash': '—', 'sim': '~', '&': '&amp;', '$': '$', '%': '%', ',': '\u2009', ' ': ' ', '_': '_', '#': '#'}
SKIP = {'footnotesize', 'scriptsize', 'small', 'sffamily', 'bfseries', 'normalfont', 'medskip', 'smallskip', 'bigskip', 'centering', 'noindent'}

def inl(s):
    out = []; i = 0; n = len(s)
    while i < n:
        c = s[i]
        if c == '\\':
            if s[i+1:i+2] == '\\':
                i += 2
                if s[i:i+1] == '[':   # \\[2pt]
                    k = s.find(']', i); i = k + 1
                out.append('<br>'); continue
            m = re.match(r'\\([A-Za-z]+)', s[i:])
            if m:
                name = m.group(1); i += len(m.group(0))
                if name in ('textbf', 'textit', 'emph', 'texttt', 'textsuperscript'):
                    while s[i:i+1] == ' ': i += 1
                    a, i = grp(s, i)
                    tag = {'textbf': 'strong', 'textit': 'em', 'emph': 'em', 'texttt': 'span', 'textsuperscript': 'sup'}[name]
                    out.append('<%s>%s</%s>' % (tag, inl(a), tag))
                elif name == 'href':
                    u, i = grp(s, i); t, i = grp(s, i)
                    out.append('<a href="%s" target="_blank" rel="noopener">%s</a>' % (html.escape(u, quote=True), inl(t)))
                elif name in SIMPLE:
                    out.append(SIMPLE[name])
                    if s[i:i+1] == ' ': i += 1
                elif name in SKIP:
                    if name in ('medskip', 'smallskip', 'bigskip'): out.append('<br>')
                    if s[i:i+1] == ' ': i += 1
                else:
                    pass  # unknown command: drop
                continue
            nxt = s[i+1:i+2]
            out.append(SIMPLE.get(nxt, nxt)); i += 2; continue
        if c == '$':
            k = s.find('$', i+1); inner = s[i+1:k]
            out.append(inl(inner)); i = k + 1; continue
        if s.startswith('---', i): out.append('—'); i += 3; continue
        if s.startswith('--', i): out.append('–'); i += 2; continue
        if s.startswith('``', i): out.append('“'); i += 2; continue
        if s.startswith("''", i): out.append('”'); i += 2; continue
        if c == '~': out.append('\u00a0'); i += 1; continue
        if c in '{}': i += 1; continue
        out.append({'<': '&lt;', '>': '&gt;', '&': '&amp;'}.get(c, c)); i += 1
    r = ''.join(out)
    if not SHOW_PNR:
        r = re.sub(r'PNR [A-Z0-9]{6}', 'PNR on file', r)
    return r

def args(line, name, nreq, opt=True):
    i = len(name)
    o = None
    if opt and line[i:i+1] == '[':
        k = line.index(']', i); o = line[i+1:k]; i = k + 1
    vals = []
    for _ in range(nreq):
        while line[i:i+1] == ' ': i += 1
        v, i = grp(line, i); vals.append(v)
    return o, vals

# ---------- timeline items ----------
def ev(line):
    c, (t, ti, no, tag) = args(line, r'\evcard', 4)
    c = c or 'navy'
    h = '<article class="ev c-%s"><div class="evt"><span class="time">%s</span>%s</div><h3>%s</h3>' % (c, inl(t), ('<span class="tag">%s</span>' % inl(tag)) if tag.strip() else '', inl(ti))
    if no.strip(): h += '<p>%s</p>' % inl(no)
    return h + '</article>'

def tr(line):
    cost, (t, route, dur, det) = args(line, r'\travel', 4)
    meta = [inl(dur)] + ([inl(cost)] if cost and cost.strip() else [])
    h = '<details class="tr"><summary><span class="ttime">%s</span><span class="troute">%s</span><span class="tmeta">%s</span></summary>' % (inl(t), inl(route), ' · '.join(meta))
    if det.strip(): h += '<p>%s</p>' % inl(det)
    return h + '</details>'

def timeline(lines):
    out = []
    for l in lines:
        if l.startswith(r'\evcard'): out.append(ev(l))
        elif l.startswith(r'\travel'): out.append(tr(l))
    return '<div class="timeline">' + '\n'.join(out) + '</div>'

# ---------- reference cards ----------
def table(body):
    rows = [r for r in re.split(r'\\\\(?:\[\d+pt\])?', body) if r.strip()]
    h = '<div class="tbl"><table>'
    for k, r in enumerate(rows):
        cells = re.split(r'(?<!\\)&', r)
        tag = 'th' if k == 0 else 'td'
        h += '<tr>' + ''.join('<%s>%s</%s>' % (tag, inl(x.strip()), tag) for x in cells) + '</tr>'
    return h + '</table></div>'

def card_body(lines):
    out = []; para = []; i = 0
    def flush():
        nonlocal para
        t = ' '.join(para).strip()
        if t: out.append('<p>%s</p>' % inl(t))
        para = []
    while i < len(lines):
        l = lines[i].strip()
        if l.startswith(r'\begin{itemize}'):
            flush(); items = []
            i += 1
            while not lines[i].strip().startswith(r'\end{itemize}'):
                m = re.match(r'\\item\s*(.*)', lines[i].strip())
                if m: items.append(m.group(1))
                i += 1
            out.append('<ul>' + ''.join('<li>%s</li>' % inl(x) for x in items) + '</ul>')
        elif '\\begin{tabular}' in l:
            flush(); buf = []
            i += 1
            while '\\end{tabular}' not in lines[i]:
                buf.append(lines[i]); i += 1
            out.append(table('\n'.join(buf)))
        elif l in ('\\medskip', '') or l.startswith('{\\footnotesize\\sffamily'):
            if l == '': flush()
        else:
            para.append(l)
        i += 1
    flush()
    return ''.join(out)

def section_html(title, body_lines, sid, kind='ref'):
    out = []; i = 0; tl = []; para = []
    def ftl():
        nonlocal tl
        if tl: out.append(timeline(tl)); tl = []
    def fpara():
        nonlocal para
        t = ' '.join(para).strip()
        if t: out.append('<p class="lead">%s</p>' % inl(t))
        para = []
    while i < len(body_lines):
        l = body_lines[i].strip()
        m = re.match(r'\\begin\{refcard\}(?:\[(\w+)\])?\{(.*)\}$', l)
        if l.startswith(r'\evcard') or l.startswith(r'\travel'):
            fpara(); tl.append(l)
        elif m:
            fpara(); ftl(); i += 1; b = []
            while not body_lines[i].strip().startswith(r'\end{refcard}'):
                b.append(body_lines[i]); i += 1
            out.append('<section class="card c-%s"><h3>%s</h3>%s</section>' % (m.group(1) or 'navy', inl(m.group(2)), card_body(b)))
        elif l.startswith(r'\newpage') or l.startswith('%') or not l:
            if not l: fpara()
        elif l.startswith('{\\footnotesize Sources'):
            fpara(); ftl(); out.append('<p class="src">%s</p>' % inl(l))
        else:
            ftl(); para.append(l)
        i += 1
    fpara(); ftl()
    return '<section class="block" id="%s"><h2>%s</h2>%s</section>' % (sid, inl(title), ''.join(out))

# ---------- read the source ----------
tex = SRC.read_text(encoding='utf-8')
body = tex.split(r'\begin{document}', 1)[1].split(r'\end{document}')[0]
lines = body.split('\n')

days = []   # (id, badge, date, title, lines)
sections = []  # (title, lines)
cur = None; mode = None
for l in lines:
    s = l.strip()
    if s.startswith(r'\dayheading'):
        _, (b, d, t) = args(s, r'\dayheading', 3, opt=False)
        cur = [b, d, t, []]; days.append(cur); mode = 'day'
    elif s.startswith(r'\section*'):
        t, _ = grp(s, len(r'\section*'))
        cur = [t, []]; sections.append(cur); mode = 'sec'
    elif cur is not None:
        if s.startswith(r'\newpage') and mode == 'day':
            mode = 'wait'   # trailing \newpage before next section
            continue
        (cur[3] if mode == 'day' else cur[1]).append(l) if mode in ('day', 'sec') else None

DAYS_HTML = []; NAV = []
for b, d, t, ls in days:
    did = 'day-' + re.sub(r'[^0-9]+', '-', inl(b)).strip('-').split('-')[0]
    NAV.append((did, 'Day ' + inl(b)))
    DAYS_HTML.append('<section class="day" id="%s"><header><span class="badge">Day %s</span><div><h2>%s</h2><p class="date">%s</p></div></header>%s</section>'
                     % (did, inl(b), inl(t), inl(d), timeline([x.strip() for x in ls])))

secs_html = []
for t, ls in sections:
    sid = re.sub(r'[^a-z0-9]+', '-', html.unescape(inl(t)).lower().replace('&', '')).strip('-')
    secs_html.append((sid, inl(t), section_html(t, ls, sid)))
SEC_NAV = {'return-flights-4-5-january': 'Flights home', 'planning-citypass-practical-notes': 'CityPASS',
           'reference-day-highlights': 'Highlights', 'reference-broadway-show-options': 'Broadway',
           'reference-three-churches-for-mass': 'Mass', 'transport-airport-transfers-for-five': 'Airport',
           'transport-getting-around-new-york': 'Getting around'}
for sid, t, _ in secs_html: NAV.append((sid, SEC_NAV.get(sid, t)))

TEMPLATE = (HERE / 'site_template.html').read_text(encoding='utf-8')
page = (TEMPLATE.replace('%%NAV%%', ''.join('<a href="#%s">%s</a>' % n for n in NAV))
        .replace('%%DAYS%%', '\n'.join(DAYS_HTML))
        .replace('%%SECTIONS%%', '\n'.join(h for _, _, h in secs_html)))
OUT.mkdir(exist_ok=True)
(OUT / 'index.html').write_text(page, encoding='utf-8')
print('built', len(days), 'days,', len(sections), 'sections; PNRs', 'shown' if SHOW_PNR else 'hidden')
