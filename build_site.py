#!/usr/bin/env python3
"""Builds the static Vercel site (site/index.html) from ny_itinerary.tex.
Usage: python3 build_site.py            (PNR booking references hidden)
       SHOW_PNR=1 python3 build_site.py (PNRs shown -- only for a private deployment)"""
import re, os, html, pathlib, urllib.parse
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


HOTEL = 'Sheraton Tribeca New York Hotel, 370 Canal St, New York, NY 10013'
JFK8 = 'JFK Airport Terminal 8, Queens, NY'
STP = "St. Patrick's Cathedral, 5th Ave, New York, NY"
RC = 'Rockefeller Center, New York, NY'
ToR = 'Top of the Rock entrance, 50 W 50th St, New York, NY'
AMNH = 'American Museum of Natural History, 200 Central Park West, New York, NY'
ZOO = 'Central Park Zoo, 830 5th Ave, New York, NY'
CENTURY = 'Century 21 NYC, 22 Cortlandt St, New York, NY'
PIER = 'Pier 36 NYC, 299 South St, New York, NY'
GATSBY = 'Broadway Theatre, 1681 Broadway, New York, NY'
GUGGENHEIM = 'Solomon R. Guggenheim Museum, 1071 5th Ave, New York, NY'
NEW_WORLD = 'New World Stages, 340 W 50th St, New York, NY'
TIMES_SQUARE = 'Times Square, New York, NY'
JOSEPH = "St. Joseph's Church, 371 6th Ave, New York, NY"
RADIO_CITY = 'Radio City Music Hall, 1260 6th Ave, New York, NY'
ST_FRANCIS = "St. Francis of Assisi Church, 135 W 31st St, New York, NY"
BATTERY = 'Castle Clinton National Monument, Battery Park, New York, NY'
DYK = '84th St & 12th Ave, Brooklyn, NY 11228'
W4 = 'West 4th St-Washington Sq subway station, New York, NY'
# (day, nth travel leg in that day) -> (origin, destination, mode)   mode: transit | walking
LEGS = {
 ('1', 2): (JFK8, HOTEL, 'transit'),
 ('2', 1): (HOTEL, ToR, 'transit'),
 ('2', 2): (RC, STP, 'walking'),
 ('2', 3): (RC, RADIO_CITY, 'walking'),
 ('2', 4): (RADIO_CITY, HOTEL, 'transit'),
 ('3', 1): (HOTEL, BATTERY, 'transit'),
 ('3', 3): ('Stone Street, New York, NY', HOTEL, 'walking'),
 ('4', 1): (HOTEL, 'Brooklyn Bridge pedestrian entrance, Centre St & Park Row, New York, NY', 'walking'),
 ('4', 2): ('Brooklyn Bridge Promenade at Washington St & Prospect St, Brooklyn, NY', 'Brooklyn Bridge Park, Brooklyn, NY', 'walking'),
 ("4", 3): ("Juliana's Pizza, 19 Old Fulton St, Brooklyn, NY", DYK, 'transit'),
 ('4', 4): ('86 St subway station, 4th Ave, Brooklyn, NY', DYK, 'walking'),
 ('4', 5): (DYK, HOTEL, 'transit'),
 ('5', 1): (HOTEL, AMNH, 'transit'),
 ('5', 2): (AMNH, ZOO, 'walking'),
 ('5', 3): (ZOO, CENTURY, 'transit'),
 ('5', 4): (CENTURY, HOTEL, 'walking'),
 ('6', 1): (HOTEL, 'Grand Central Terminal, 89 E 42nd St, New York, NY', 'transit'),
 ('6', 2): ('Grand Central Terminal, 89 E 42nd St, New York, NY', 'Empire State Building, 20 W 34th St, New York, NY', 'walking'),
 ('6', 3): ('Empire State Building, 20 W 34th St, New York, NY', HOTEL, 'transit'),
 ('6', 4): (HOTEL, PIER, 'walking'),
 ('6', 5): (PIER, HOTEL, 'walking'),
 ('7', 1): ('Spring St & Broadway, New York, NY', ST_FRANCIS, 'transit'),
 ('7', 2): (ST_FRANCIS, GATSBY, 'walking'),
 ('7', 3): (GATSBY, "Hell's Kitchen, New York, NY", 'walking'),
 ('7', 4): ("Hell's Kitchen, New York, NY", HOTEL, 'transit'),
 ('8', 1): (HOTEL, 'The Metropolitan Museum of Art, 1000 5th Ave, New York, NY', 'transit'),
 ('8', 2): ('The Metropolitan Museum of Art, 1000 5th Ave, New York, NY', 'Bethesda Terrace, Central Park, New York, NY', 'walking'),
 ('8', 3): ('5th Ave & 59th St, New York, NY', HOTEL, 'transit'),
 ('9', 1): (HOTEL, GUGGENHEIM, 'transit'),
 ('9', 2): (GUGGENHEIM, TIMES_SQUARE, 'transit'),
 ('9', 3): (TIMES_SQUARE, NEW_WORLD, 'walking'),
 ('9', 4): (NEW_WORLD, JOSEPH, 'transit'),
 ('9', 5): (JOSEPH, HOTEL, 'walking'),
 ('10', 1): (HOTEL, 'National 9/11 Memorial & Museum, 180 Greenwich St, New York, NY', 'walking'),
 ('10', 2): ('National 9/11 Memorial & Museum, 180 Greenwich St, New York, NY', HOTEL, 'walking'),
 ('10', 3): (HOTEL, JFK8, 'transit'),
}
def map_directions(leg, label):
    o, d, m = leg
    u = 'https://www.google.com/maps/dir/?api=1&amp;origin=%s&amp;destination=%s&amp;travelmode=%s' % (urllib.parse.quote_plus(o), urllib.parse.quote_plus(d), m)
    return '<a class="dir" href="%s" target="_blank" rel="noopener">%s</a>' % (u, label)

# The Century 21 transfer has two different starting points depending on the zoo.
ALTERNATE_LEGS = {
 ('5', 3): ((AMNH, CENTURY, 'transit'), 'Transit if skipping the zoo'),
}

EVENT_LOCATIONS = {
 'Top of the Rock': ToR,
 'Statue City Cruises — Battery Park security': BATTERY,
 'Time Out Market walk-through & DUMBO': 'Time Out Market, 55 Water St, Brooklyn, NY',
 'Century 21 shopping': CENTURY,
 "Liberty Belle Yacht — New Year's Eve cruise": PIER,
 'The Great Gatsby — Broadway Theatre': GATSBY,
 'Optional Central Park Zoo': ZOO,
 'Solomon R. Guggenheim Museum': GUGGENHEIM,
 'The Play That Goes Wrong — New World Stages': NEW_WORLD,
}

# ---------- timeline items ----------
KEY = {'d': 'x', 'n': 0}
def timing(t):
    m = re.match(r'^(?:Around\s+)?(\d\d:\d\d)(?:\s*(?:--|–)\s*(\d\d:\d\d))?', t.strip())
    return (m.group(1), m.group(2) or '') if m else ('', '')

def ev(line):
    c, (t, ti, no, tag) = args(line, r'\evcard', 4)
    c = c or 'navy'
    KEY['n'] += 1
    st, en = timing(t)
    name = html.unescape(re.sub(r'<[^>]+>', '', inl(ti)))
    q = urllib.parse.quote_plus(EVENT_LOCATIONS.get(name, name + ' New York'))
    maplink = '' if c == 'flightblue' else '<a class="map" href="https://www.google.com/maps/search/?api=1&amp;query=%s" target="_blank" rel="noopener">Map</a>' % q
    h = '<article class="ev c-%s" data-k="%s-%d" data-s="%s" data-e="%s"><button class="chk" aria-label="Mark done" aria-pressed="false"></button><div class="evb"><div class="evt"><span class="time">%s</span>%s</div><h3>%s</h3>' % (c, KEY['d'], KEY['n'], st, en, inl(t), ('<span class="tag">%s</span>' % inl(tag)) if tag.strip() else '', inl(ti))
    if no.strip(): h += '<p>%s</p>' % inl(no)
    if maplink: h += '<div class="acts">%s</div>' % maplink
    return h + '</div></article>'

def tr(line):
    cost, (t, route, dur, det) = args(line, r'\travel', 4)
    KEY['t'] = KEY.get('t', 0) + 1
    links = []
    if KEY['d'].startswith('d'):
        key = (KEY['d'][1:], KEY['t'])
        leg = LEGS.get(key)
        if leg:
            label = 'Walking directions' if leg[2] == 'walking' else 'Transit directions'
            if key in ALTERNATE_LEGS:
                label = 'Transit from the zoo'
            links.append(map_directions(leg, label))
        if key in ALTERNATE_LEGS:
            links.append(map_directions(*ALTERNATE_LEGS[key]))
    meta = [inl(dur)] + ([inl(cost)] if cost and cost.strip() else [])
    h = '<div class="trw"><details class="tr"><summary><span class="ttime">%s</span><span class="troute">%s</span><span class="tmeta">%s</span></summary>' % (inl(t), inl(route), ' · '.join(meta))
    if det.strip(): h += '<p>%s</p>' % inl(det)
    h += '</details>'
    if links: h += '<div class="dirrow">%s</div>' % ' &nbsp; '.join(links)
    return h + '</div>'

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

ISO = {'1': '2026-12-26', '2': '2026-12-27', '3': '2026-12-28', '4': '2026-12-29', '5': '2026-12-30',
       '6': '2026-12-31', '7': '2027-01-01', '8': '2027-01-02', '9': '2027-01-03', '10': '2027-01-04'}
DAYS_HTML = []; CHIPS_TRIP = []; CHIPS_INFO = []
ids = []
for b_, d, t, ls in days:
    num = re.sub(r'[^0-9]+', '-', inl(b_)).strip('-').split('-')[0]
    did = 'day-' + num
    ids.append(did)
    KEY['d'] = 'd' + num; KEY['n'] = 0; KEY['t'] = 0
    wd, dn = html.unescape(inl(d)).split()[:2]
    CHIPS_TRIP.append('<a href="#%s" data-id="%s"><small>%s</small><b>%s</b></a>' % (did, did, wd[:3], dn))
    DAYS_HTML.append('<section class="panel day" id="%s" data-tab="trip" data-date="%s"><header><span class="badge">Day %s</span><div><h2>%s</h2><p class="date">%s</p></div></header>%s<div class="pager"><a data-dir="-1">‹ Previous day</a><a data-dir="1">Next day ›</a></div></section>'
                     % (did, ISO[num], inl(b_), inl(t), inl(d), timeline([x.strip() for x in ls])))

LABEL = {'return-flights-4-5-january': 'Flights home', 'planning-citypass-practical-notes': 'CityPASS',
         'reference-day-highlights': 'Highlights', 'reference-broadway-show-options': 'Theatre',
         'reference-three-churches-for-mass': 'Mass', 'transport-airport-transfers-for-five': 'Airport',
         'transport-getting-around-new-york': 'Subway'}
secs_html = []
for t, ls in sections:
    sid = re.sub(r'[^a-z0-9]+', '-', html.unescape(inl(t)).lower().replace('&', '')).strip('-')
    if sid == 'reference-theatre-performances':
        sid = 'reference-broadway-show-options'
    KEY['d'] = 's' + str(len(secs_html)); KEY['n'] = 0; KEY['t'] = 0
    h = section_html(t, ls, sid).replace('<section class="block" id="%s">' % sid, '<section class="panel info" id="%s" data-tab="info">' % sid, 1)
    secs_html.append(h)
    CHIPS_INFO.append('<a href="#%s" data-id="%s">%s</a>' % (sid, sid, LABEL.get(sid, inl(t))))

TEMPLATE = (HERE / 'site_template.html').read_text(encoding='utf-8')
page = (TEMPLATE.replace('%%CHIPS_TRIP%%', ''.join(CHIPS_TRIP))
        .replace('%%CHIPS_INFO%%', '<a href="#essentials" data-id="essentials">Essentials</a>' + ''.join(CHIPS_INFO))
        .replace('%%PANELS%%', '\n'.join(DAYS_HTML) + '\n' + '\n'.join(secs_html)))
OUT.mkdir(exist_ok=True)
(OUT / 'index.html').write_text(page, encoding='utf-8')
print('built', len(days), 'days,', len(sections), 'sections; PNRs', 'shown' if SHOW_PNR else 'hidden')
