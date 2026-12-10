#!/usr/bin/env python3
"""Build content/publications.md from the Scholar dumps and SIGAA defense lists."""
import re, sys, pathlib

ROOT = pathlib.Path(sys.argv[1])          # path to the Hugo site repo
P = pathlib.Path(__file__).parent

def parse_scholar(path):
    blocks = [b for b in path.read_text().split('\n\n') if b.strip()]
    out = []
    for b in blocks:
        ls = [l for l in b.splitlines() if l.strip()]
        if len(ls) < 4 or not re.fullmatch(r'\d{4}', ls[-1].strip()):
            continue
        out.append(dict(title=ls[0].strip(), authors=ls[1].strip(), venue=ls[2].strip(), year=int(ls[-1])))
    return out

joao = parse_scholar(P / 'joao_scholar.txt')
gil = parse_scholar(P / 'gilberto_scholar_extra.txt')

# Excluded from João's profile: outside the group's field (climate, nanomaterials, magnetism,
# astrophysics, soft matter, physics education). Listed for João's review.
EXCLUDE = [
    'W Transform: an additional', 'Self-assembled clusters', 'Kolakoski', 'Ultra-cool Dwarfs',
    'climate', 'Climate', 'Coupled Model Intercomparison', 'microfluidic', 'nanoscale shape',
    'nanosheet', 'hyperthermia', 'Heusler', 'spin Seebeck', 'WRF model', 'catenary',
    'nano shapes', 'Noise induced phase transition', 'drought', 'Gold Nanoparticles',
]
# Duplicates: keep the first occurrence of these titles (journal version preferred by order below)
DROP_EXACT = {
    ('Source wavelet estimation with machine learning and generalized seismic wavelets', 'JOURNAL OF APPLIED GEOPHYSICS 251'),
    ('A robust sequential difference time-lapse seismic full-waveform inversion method', 'International Meeting for Applied Geoscience and Energy (IMAGE)'),
}

def keep(p):
    return not any(k in p['title'] for k in EXCLUDE) and (p['title'], p['venue']) not in DROP_EXACT

pubs = [p for p in joao if keep(p)] + gil
# de-duplicate by normalized title
seen, uniq = set(), []
for p in pubs:
    k = re.sub(r'[^a-z0-9]', '', p['title'].lower())
    if k in seen: continue
    seen.add(k); uniq.append(p)
excluded = [p for p in joao if not keep(p) and (p['title'], p['venue']) not in DROP_EXACT]

# Links from the old site (2019 and earlier)
OLD_LINKS = {
    'Using fish lateral line sensing to improve seismic acquisition and processing': 'https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0213847',
    'Full-waveform inversion with subsurface fractal information and variable model uncertainties': 'https://sbgf.org.br/mysbgf/eventos/expanded_abstracts/16th_CISBGf/session/FULL%20WAVEFORM%20INVERSION%20-%20FWI/Full-waveform%20inversion%20with%20subsurface%20fractal%20information%20and%20variable%20model%20uncertainties.pdf',
    'Bioinspired strategy for FWI using frequency alternate grouping': 'https://sbgf.org.br/mysbgf/eventos/expanded_abstracts/16th_CISBGf/Bioinspired%20strategy%20for%20FWI%20using%20frequency%20alternate%20grouping.pdf',
    'Frequency-domain full waveform inversion strategy using offset-weighted signals': 'https://sbgf.org.br/mysbgf/eventos/expanded_abstracts/16th_CISBGf/Frequency-domain%20full%20waveform%20inversion%20strategy%20using%20offset-weighted%20signals.pdf',
    'A Bayesian Approach for Full-waveform Inversion Using Wide-aperture Seismic Data': 'https://www.earthdoc.org/content/papers/10.3997/2214-4609.201902271',
    'Misfit function for full waveform inversion based on Shannon entropy for deeper velocity model updates': 'https://library.seg.org/doi/abs/10.1190/segam2019-3214969.1',
    'Full-waveform inversion with fractality information of the subsurface': 'https://library.seg.org/doi/10.1190/segam2019-3216601.1',
    'A hybrid regularization scheme combining Tikhonov stabilizer with Cauchy function for multiscale frequency domain full-waveform inversion': 'https://library.seg.org/doi/abs/10.1190/segam2019-3216751.1',
}
# Old-site entries not present in the Scholar dumps
OLD_EXTRA = [
    dict(title='Frequency-domain full waveform inversion strategy using offset-weighted signals', authors='S da Silva, C da Costa, P Carvalho, JM de Araújo, G Corso', venue='16th International Congress of the Brazilian Geophysical Society', year=2019),
    dict(title='Velocity model building with entropic methods in the full-waveform inversion (FWI) to subsoil imaging', authors='SLEF da Silva, PTC Carvalho, G Corso', venue='https://www.researchgate.net/publication/335173025', year=2018),
    dict(title='Compressive sensing and entropy in seismic signals', authors='', venue='http://www.sciencedirect.com/science/article/pii/S0378437117302832', year=2017),
    dict(title='Estratégia híbrida de otimização sem derivadas para a inversão completa da forma da onda', authors='', venue='http://www2.ifrn.edu.br/ojs/index.php/HOLOS/article/view/5445', year=2017),
    dict(title='Improving the analysis of well-logs by wavelet cross-correlation', authors='', venue='http://www.sciencedirect.com/science/article/pii/S0378437114007857', year=2013),
    dict(title='Seismic denoising using curvelet analysis', authors='', venue='http://www.sciencedirect.com/science/article/pii/S0378437111002834', year=2012),
]
for e in OLD_EXTRA:
    k = re.sub(r'[^a-z0-9]', '', e['title'].lower())
    if k not in seen:
        seen.add(k); uniq.append(e)
# Bioinspired: use the old site's author list
for p in uniq:
    if p['title'].startswith('Bioinspired strategy'):
        p['authors'] = 'S da Silva, JM de Araújo, L Lucena, G Corso'

def fmt(p):
    t = p['title']
    link = OLD_LINKS.get(t)
    venue = p['venue']
    if venue.startswith('http'):
        link, venue = venue, ''
    if venue == '(no venue listed)': venue = ''
    s = f"[{t}]({link})" if link else t
    parts = [s]
    if p['authors']: parts.append(p['authors'])
    if venue: parts.append(f"*{venue}*")
    return '- ' + ' — '.join(parts) + '.'

# Theses
ACR = {'fwi','obn','pgf','rpgf','pso','cuda','dfa','1d','2d','3d','rj','k-means','xgboost','wavenet','q-gaussiana','tsallis','renyi','rényi','green\'s','nelder-mead','monte','carlo','hamiltoniano'}
def sentence(t):
    words = t.lower().split()
    out = []
    for i, w in enumerate(words):
        if w.strip('.,:;()') in ACR: out.append(w.upper() if w.strip('.,:;()') in {'fwi','obn','pgf','rpgf','pso','cuda','dfa','1d','2d','3d','rj'} else w.capitalize())
        elif i == 0: out.append(w.capitalize())
        else: out.append(w)
    s = ' '.join(out)
    s = s.replace('k-means', 'K-means').replace('xgboost', 'XGBoost').replace('wavenet', 'WaveNet').replace('Monte carlo', 'Monte Carlo').replace('green\'s', "Green's").replace('q-gaussiana', 'q-gaussiana').replace('tsallis','Tsallis').replace('renyi','Rényi').replace('nelder-mead','Nelder-Mead').replace('hamiltoniano','hamiltoniano').replace('patched', 'Patched').replace(' pgf ', ' PGF ')
    return s

def name(n):
    small = {'de','da','do','das','dos','e'}
    return ' '.join(w.lower() if w.lower() in small else w.capitalize() for w in n.split())

THESIS_EXCLUDE = ['TRANSPORTE ANÔMALO', 'ODONTOCETOS', 'NANOPARTÍCULAS', 'SOUNDSCAPES', 'TERMOELÉTRICOS', 'GRUPO VOTANTE', 'AVALANCHES', 'CAMINHANTES', 'INVARIÂNCIA DE ESCALA', 'FILOGENIA', 'ANINHAMENTO', 'BOMBEIO']
theses, th_excl = [], []
for f, prog in [('defesas_ppgf.txt', 'PPGF'), ('defesas_ppgcep.txt', 'PPGCEP')]:
    for l in (P / f).read_text().splitlines():
        if not re.match(r'[DT]\|', l): continue
        kind, year, student, title, adv, date = l.split('|')
        rec = dict(kind='Ph.D. thesis' if kind == 'T' else "M.Sc. dissertation", year=int(year), student=name(student), title=sentence(title), adv='G. Corso' if adv == 'GC' else 'J. M. de Araújo', prog=prog, raw=title)
        (th_excl if any(k in title for k in THESIS_EXCLUDE) else theses).append(rec)

years = sorted({p['year'] for p in uniq}, reverse=True)
md = ['---', 'title: "Publications"', 'weight: 50', '---', '',
      'Journal articles and conference papers by members of the group, followed by the theses and dissertations supervised by its researchers. Author lists follow the Google Scholar profiles of J. M. de Araújo and G. Corso; an ellipsis marks authors omitted there.', '',
      '<div class="todo">[A COMPLETAR — João: conferir a lista (gerada dos perfis Scholar em 10/12/2026); publicações de outras áreas dos dois perfis foram deixadas de fora — ver lista no chat. Links/DOIs podem ser acrescentados depois.]</div>', '',
      '## Articles and conference papers', '']
for y in years:
    md.append(f'### {y}'); md.append('')
    for p in [p for p in uniq if p['year'] == y]:
        md.append(fmt(p))
    md.append('')
md += ['## Theses and dissertations', '',
       'Supervised by researchers of the group in the Graduate Program in Physics (PPGF) and the Graduate Program in Petroleum Science and Engineering (PPGCEP) of UFRN.', '']
for y in sorted({t['year'] for t in theses}, reverse=True):
    md.append(f'### {y}'); md.append('')
    for t in sorted([t for t in theses if t['year'] == y], key=lambda t: t['kind']):
        md.append(f"- **{t['student']}** — *{t['title']}*. {t['kind']}, {t['prog']}/UFRN. Supervisor: {t['adv']}.")
    md.append('')
(ROOT / 'content' / 'publications.md').write_text('\n'.join(md))
print(f'{len(uniq)} publications, {len(theses)} theses written')
print('\nEXCLUDED PUBLICATIONS (other fields):')
for p in excluded: print(f"  {p['year']} {p['title']}")
print('\nEXCLUDED THESES (other fields):')
for t in th_excl: print(f"  {t['year']} {t['student']} — {t['raw'][:70]}")
