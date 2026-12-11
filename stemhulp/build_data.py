import csv, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
from meta import ORDER, META, SUB, NAMES
rows = list(csv.DictReader(open(ROOT / 'data' / 'stemhulp' / 'stemhulp_topics.csv', encoding='utf-8')))
st = {}
for r in rows:
    t = st.setdefault(r['topic_id'], dict(id=r['topic_id'], theme=SUB[r['substance']], title=r['topic'], text=r['statement'], answers={}))
    kind = 'stem' if r['source'].startswith('stemming') else ('woorden' if r['source'] else '')
    t['answers'][r['party']] = dict(pos={'eens':'E','oneens':'O','neutraal':'N','onbekend':'U'}[r['position']], src=r['source'], ref=r['ref'], url=r['url'], quote=r['quote'], note=r['note'], kind=kind)
out = []
for i in ORDER:
    t = st[i]; ax, d, info = META[i]; t.update(axis=ax, dir=d, info=info); out.append(t)
data = dict(statements=out, parties=[dict(id=k, name=v) for k, v in NAMES.items()], updated='9 november 2026')
# ---------- Bronnen tab: every source in the CSV, by category, with the statements and parties that use it
from html import escape
CATS = [('verkiezingsprogramma 2025', 'Verkiezingsprogramma’s 2025', 'Eigen woorden. Eerste bron voor elk standpunt.'),
        ('verkiezingsprogramma 2023', 'Verkiezingsprogramma’s 2023', 'Alleen gebruikt als het programma van 2025 over een onderwerp zwijgt.'),
        ('stemhulp', 'Stemhulpen 2025', 'Toelichtingen van partijen bij de StemWijzer en antwoorden in de Cannabis-Kieswijzer.'),
        ('motie (indiener)', 'Moties en amendementen die een partij zelf indiende', 'Telt als eigen woorden voor de indiener en mede-indieners.'),
        ('schriftelijke vragen', 'Schriftelijke vragen', 'Vragen van Kamerleden aan het kabinet.'),
        ('debat Tweede Kamer', 'Debatten in de Tweede Kamer (Handelingen)', 'Uitspraken van Kamerleden, geciteerd uit het stenogram of het officiële verslag van de Tweede Kamer. Plenaire debatten zijn gevonden via gehoord.de; daar opent de link het fragment.'),
        ('debat Eerste Kamer', 'Debatten in de Eerste Kamer', 'Uitspraken van senatoren, uit de gecorrigeerde verslagen van de Eerste Kamer. Senatoren kunnen soms anders denken dan hun fractie in de Tweede Kamer.'),
        ('stemming Tweede Kamer', 'Stemmingen in de Tweede Kamer', 'Gebruikt als een partij zich nergens in eigen woorden heeft uitgesproken. Zegt minder over haar motieven.')]
EXTRA = [('Data en zoekhulpen', 'Gebruikt om bronnen te vinden, niet als bron voor een standpunt.', [
    ('DNPP-repository: verkiezingsprogramma’s', 'https://dnpprepo.ub.rug.nl/'),
    ('Open data Tweede Kamer (stemmingen, moties, schriftelijke vragen)', 'https://opendata.tweedekamer.nl/'),
    ('gehoord.de: transcripties van Kamerdebatten', 'https://gehoord.de/beraadslagingen'),
    ('Stenogrammen (Handelingen) via het gegevensmagazijn van de Tweede Kamer', 'https://opendata.tweedekamer.nl/documentatie/verslag'),
    ('ikregeer.nl: stemgedrag per partij', 'https://ikregeer.nl/'),
    ('ikformeer.nl: StemWijzer 2025 per partij', 'https://ikformeer.nl/'),
    ('Kieskompas 2025 (doorzocht; geen bruikbare stellingen over drugs)', 'https://www.kieskompas.nl/'),
    ('Eerste Kamer: verslagen en dossier Drugbeleid', 'https://www.eerstekamer.nl/'),
    ('Officiële bekendmakingen: Kamerstukken en Handelingen', 'https://zoek.officielebekendmakingen.nl/')])]
def cat_of(src):
    if src in ('StemWijzer 2025', 'Cannabis-Kieswijzer 2025'): return 'stemhulp'
    if src == 'amendement (indiener)': return 'motie (indiener)'
    return src
def sources_html(rows):
    groups = {}
    for r in rows:
        if not r['source']: continue
        if r['source'].startswith('verkiezingsprogramma'):
            key = (r['party'],); title = f"{r['party']}: {r['source']}"; url = r['url'].split('#')[0]
        elif r['source'] == 'StemWijzer 2025':
            key = ('SW', r['party']); title = f"StemWijzer 2025: {r['party']}"; url = r['url']
        elif r['source'] == 'Cannabis-Kieswijzer 2025':
            key = ('CK',); title = 'Cannabis-Kieswijzer 2025'; url = r['url']
        elif r['source'] == 'stemming Tweede Kamer':
            key = (r['ref'],); title = (r['quote'].split(': ', 1)[-1] or r['ref']) + f" ({r['ref']})"; url = r['url']
        elif r['source'] in ('motie (indiener)', 'amendement (indiener)'):
            key = (r['ref'],); title = f"{r['quote']} ({r['ref']})"; url = r['url']
        else:
            key = (r['url'],); title = r['ref']; url = r['url']
        g = groups.setdefault(cat_of(r['source']), {}).setdefault(key, dict(title=title, url=url, uses=set()))
        g['uses'].add((r['topic_id'], r['topic'], r['party']))
    out = ['<div class="stack report" style="gap:28px"><div class="stack"><h1>Bronnen</h1>',
           '<p class="lead">Alle bronnen achter de standpunten, per soort bron. Bij elke bron staat voor welke stellingen en partijen hij is gebruikt.</p></div>']
    for cat, head, note in CATS:
        items = groups.get(cat, {})
        if not items: continue
        lis = []
        for g in sorted(items.values(), key=lambda g: g['title']):
            by_topic = {}
            for tid, topic, party in sorted(g['uses']): by_topic.setdefault((tid, topic), []).append(party)
            one = len({u[2] for u in g['uses']}) == 1
            uses = ('Stellingen: ' + ', '.join(escape(t) for (tid, t) in by_topic)) if one else '; '.join(f"{escape(t)}: {escape(', '.join(ps))}" for (tid, t), ps in by_topic.items())
            lis.append(f'<li><a href="{escape(g["url"])}" target="_blank" rel="noopener">{escape(g["title"])}</a><span class="src">{uses}</span></li>')
        out.append(f'<div class="card stack"><h2>{escape(head)} <span class="count">({len(items)})</span></h2><p class="note">{escape(note)}</p><ul class="srclist">{"".join(lis)}</ul></div>')
    for head, note, links in EXTRA:
        lis = ''.join(f'<li><a href="{escape(u)}" target="_blank" rel="noopener">{escape(t)}</a></li>' for t, u in links)
        out.append(f'<div class="card stack"><h2>{escape(head)}</h2><p class="note">{escape(note)}</p><ul class="srclist">{lis}</ul></div>')
    return ''.join(out) + '</div>'

# write the page: template.html with the data, the report (verantwoording.html) and the Dutch party map inlined
import base64
payload = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
report = (HERE / 'verantwoording.html').read_text(encoding='utf-8')
party_map = 'data:image/png;base64,' + base64.b64encode((ROOT / 'output' / 'fig_party_map_stemhulp_nl.png').read_bytes()).decode()
page = (HERE / 'template.html').read_text(encoding='utf-8')
# data collection config: Supabase project URL and anon (public) key in collect.json; empty values = nothing is stored
cfg = json.loads((HERE / 'collect.json').read_text(encoding='utf-8')) if (HERE / 'collect.json').exists() else {}
collect = json.dumps(dict(url=cfg.get('url', '').rstrip('/'), key=cfg.get('anon_key', ''), table=cfg.get('table', 'responses'), version=data['updated']))
ICON = ROOT / 'assets' / 'icon'
b64 = lambda f, mime: f'data:{mime};base64,' + base64.b64encode((ICON / f).read_bytes()).decode()
page = page.replace('__ICON__', b64('favicon.svg', 'image/svg+xml')).replace('__MARK__', b64('icoon-kop.svg', 'image/svg+xml')).replace('__TOUCH__', b64('icoon-stemhulp-180.png', 'image/png')).replace('__COLLECT__', collect).replace('__DATA__', payload).replace('__REPORT__', report).replace('__MAP__', party_map).replace('__SOURCES__', sources_html(rows))
(HERE / 'drugskompas.html').write_text(page, encoding='utf-8')
print(len(out), sum(len(json.dumps(x)) for x in out))

# item list for the R map: axis (x = illegale drugs, y = alcohol en tabak) and direction (+1: eens is minder streng)
with open(ROOT / 'data' / 'stemhulp' / 'stemhulp_items.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['topic_id', 'order', 'axis', 'dir'])
    for k, i in enumerate(ORDER, 1): w.writerow([i, k, META[i][0], META[i][1]])
