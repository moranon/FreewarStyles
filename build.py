"""Baut style.css aus quellen/. Aufruf: python3 build.py"""
import base64, collections, json, re
from pathlib import Path
R = Path(__file__).resolve().parent; Q = R/'quellen'; M = Q/'module'; G = M/'modules'; U = M/'user/zabuza/modules'
MIME = {'.svg':'image/svg+xml','.png':'image/png','.gif':'image/gif'}
def icon(name):
    p = Q/'icons'/name
    return f'url("data:{MIME[p.suffix]};base64,{base64.b64encode(p.read_bytes()).decode()}")'
AKTIV = [G/'dark/chat_colors.css', G/'dark/compact_inventory.css', M/'extern/status.css',
  G/'light/compact_status.css', G/'dark/compact_status.css',
  G/'dark/banner_shop_prices.css', G/'dark/banner_rotating_quests_dungeons.css'] + [G/f'{n}.css' for n in '''
borderless_inventory weapon_durability bigger_fast_spell_menu job_hints readable_tower_effect
map_secure_locations map_teleportation_blue map_teleportation_yellow map_teleportation_portal
map_teleportation_ring_sandwind map_teleportation_onlo map_shops map_dungeon_entrances map_mines'''.split()] + [
  M/'extern/ans.css'] + [G/f'{n}.css' for n in '''map_aggressive_npcs map_job_npcs map_fisher'''.split()] + [
  M/'extern/cnr.css'] + [G/f'{n}.css' for n in '''clan_distress_right_aligned highlight_ring_activation
highlight_job_links deactivate_worldsay settings_help highlight_finstereishöhle_symbols
highlight_target_marks fastspell_accesskeys'''.split()] + [U/f'{n}.css' for n in '''highlight_shop_selling
highlight_some_status highlight_some_fastspells highlight_some_teleportation_destinations fastspell_set_colors'''.split()]
INAKTIV = [G/'banner_stocks.css', G/'highlight_danger.css']
IMP = re.compile(r'@import url\([^)]*\);\n?')
def lies(p): return p.read_text(encoding='utf-8')
def kontrast(m):
    """Hellt zu dunkle Schriftfarben auf, bis sie auf #1b1b1b mindestens 4.5:1 erreichen."""
    h = m[2]; h = ''.join(c*2 for c in h) if len(h) == 3 else h
    rgb = [int(h[i:i+2], 16) for i in (0, 2, 4)]
    def lum(c):
        c = [x/255 for x in c]; c = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]
        return .2126*c[0] + .7152*c[1] + .0722*c[2]
    while (lum(rgb)+.05)/(lum([27]*3)+.05) < 4.5:
        rgb = [min(255, x + max(1, round((255-x)*.06))) for x in rgb]
    return m[1] + '#%02x%02x%02x' % tuple(rgb)
def einbetten(t):
    t = re.sub(r'((?<![-\w])color:\s*)#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b', kontrast, t)
    return re.sub(r'url\("?https://(?:zabuzard\.github\.io/FreewarStyles/img|pashorizer\.github\.io/images)/([\w.]+)"?\)', lambda m: icon(m[1]), t)
raus = ['@charset "UTF-8";\n/* Freewar Dunkel. Module: github.com/Zabuzard/FreewarStyles, pashorizer.github.io */\n', lies(Q/'grundstyle.css'), lies(Q/'layout.css')]
felder = collections.defaultdict(list)
for p in AKTIV:
    t = einbetten(IMP.sub('', lies(p)))
    if p.name == 'highlight_shop_selling.css':
        # auch ausserhalb von Tabellen, z. B. im Zentrallager
        t, anzahl = re.subn(r'td\.areadescription\n  table\n  b:not', 'td.areadescription\n  :is(b, span, font):not', t)
        assert anzahl == 4, anzahl
    assert t.count('{') == t.count('}'), p
    raus.append(f'\n/* ===== Modul: {p.relative_to(M)} ===== */\n{t}')
    for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', re.sub(r'/\*.*?\*/', '', t, flags=re.S)):
        c = re.search(r'content:\s*(url\([^)]*\)|"[^"]*")', body)
        if c:
            for k in re.findall(r'(#mapx-?\d+y-?\d+) a::?(before|after)', sel):
                if c[1] not in felder[k]: felder[k].append(c[1])
raus.append('\n/* ===== Felder mit mehreren Markierungen zusammengelegt ===== */\n')
n = 0
for (feld, art), w in felder.items():
    if len(w) < 2: continue
    n += 1
    if art == 'before':
        raus.append(f'{feld} a::before {{ content: ""; height: 50px; background: {", ".join(x+" no-repeat" for x in w)}; }}\n')
    else:
        raus.append(f'{feld} a::after {{ content: "{" / ".join(x[1:-1] for x in w)}"; }}\n')
def preise():
    """Spielerpreise und Hinweise neben Itemnamen. Laengere Namen stehen spaeter und gewinnen."""
    z = ['\n/* ===== Preise (Welt 7) und Hinweise: Mordino Mordas, freewar.zocker.eu ===== */\n'
         'td.areadescription b[onmouseover^="tt"]::after { font-size: 11px; font-weight: normal; color: #f0a860; }\n'
         'td.areadescription b[onmouseover^="tt"]::before { float: right; margin-left: 10px; font-size: 10px; font-weight: normal; line-height: 20px; color: #a3a3a3; }\n']
    for e in json.loads(lies(Q/'preise_w7.json')):
        n = e['name'].replace('\\', '\\\\').replace("'", "\\'")
        s = f"td.areadescription b[onmouseover^='tt(\"{n}" + ('"' if e['genau'] else '') + "']"
        if 'preis' in e: z.append(f'{s}::after {{ content: " {e["preis"]} (W7)"; }}\n')
        if 'hinweis' in e: z.append(f'{s}::before {{ content: "{e["hinweis"]}"; }}\n')
    return ''.join(z)
raus.append(preise())
raus.append('\n' + lies(Q/'anpassungen.css'))
for p in INAKTIV:
    t = re.sub(r'/\*.*?\*/', '', lies(p), flags=re.S).strip()
    raus.append(f'\n/* ===== Inaktiv, zum Aktivieren Kommentarzeichen entfernen: {p.name} =====\n{t}\n*/\n')
css = ''.join(raus)
aktiv = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
assert '@import' not in aktiv and aktiv.count('{') == aktiv.count('}')
(R/'style.css').write_text(css, encoding='utf-8')
print(f'{len(AKTIV)} Teile, {n} Felder zusammengelegt, {len(css.encode())//1024} KB')
print('Externe Adressen:', sorted(set(re.findall(r'https?://[^")\s]+', aktiv))))
alle = {p for p in G.rglob('*.css')} | set(U.glob('*.css'))
print('Nicht verwendet:', sorted(str(p.relative_to(M)) for p in alle - set(AKTIV) - set(INAKTIV)))
