# Génère la maquette statique Bam'Art (9 pages) dans le dossier donné en argument.
import os, sys, shutil
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

IN, YE, BU, PA = '#17196B', '#FFF56E', '#8B1A1A', '#F4EFE4'
V = '14'  # version des fichiers css et js, à changer pour forcer le rechargement
DEF = {'dateCourte': 'Juillet', 'dateLongue': 'Juillet 2027', 'lieu': 'Lieu à confirmer', 'horaires': 'Horaires à confirmer',
       'telephone': '+33 6 34 09 39 80', 'whatsapp': '33634093980', 'email': 'roberto.ngangoum@yahoo.fr'}
DC = f'<span data-cfg="evenement.dateCourte">{DEF["dateCourte"]}</span>'
DL = f'<span data-cfg="evenement.dateLongue">{DEF["dateLongue"]}</span>'
LIEU = f'<span data-cfg="evenement.lieu">{DEF["lieu"]}</span>'
HOR = f'<span data-cfg="evenement.horaires">{DEF["horaires"]}</span>'
TEL = f'<span data-cfg="contact.telephone">{DEF["telephone"]}</span>'
MAIL = f'<a data-cfg="contact.email" href="mailto:{DEF["email"]}" data-href="mailto:{{contact.email}}">{DEF["email"]}</a>'
WA = f'href="https://wa.me/{DEF["whatsapp"]}" data-href="https://wa.me/{{contact.whatsapp}}" target="_blank" rel="noopener"'
for d in ('css', 'js', 'images'):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)


def img(path, alt, w, h, cls='', style='', eager=False):
    c = f' class="{cls}"' if cls else ''
    s = f' style="{style}"' if style else ''
    return f'<img{c}{s} src="images/{path}" alt="{alt}" width="{w}" height="{h}"{"" if eager else " loading=\"lazy\""} decoding="async">'


P25 = '/home/user/bamart/img2025/'
ALB = [l.split()[0] for l in open(P25 + 'list.txt').read().splitlines()]


def p25(n, alt, cls='', big=False, lb=None, eager=False):
    """Photo de l'édition 2025 : miniature (ou grande taille) et lien vers la grande image pour la visionneuse."""
    sub = 'full' if big else 'thumb'
    w, h = Image.open(f'{P25}{sub}/{n}.jpg').size
    tag = img(f'2025/{sub}/{n}.jpg', alt, w, h, cls, eager=eager)
    if lb:
        return f'<a class="lb-link" href="images/2025/full/{n}.jpg" data-lb="{lb}" aria-label="Agrandir : {alt}">{tag}</a>'
    return tag


def pstrip(items, lb, cap=True):
    out = '<div class="pstrip">'
    for n, alt, c in items:
        fc = f'<figcaption>{c}</figcaption>' if cap and c else ''
        out += f'<figure>{p25(n, alt, lb=lb)}{fc}</figure>'
    return out + '</div>'


def pay(key, label, cls='btn-i btn-row', icon=True):
    return (f'<a class="{cls}" href="#paiement" data-href="{{paiement.{key}}}" data-ext data-soon="Bientôt disponible">'
            f'<span class="lbl">{label}</span>{ARROW if icon else ""}</a>')

# Portrait : fond jaune derrière la découpe transparente, en JPG léger
src = Image.open('/home/user/bamart/assets/portrait.png').convert('RGBA')
bg = Image.new('RGBA', src.size, (255, 245, 110, 255))
bg.alpha_composite(src)
os.makedirs(os.path.join(OUT, 'images'), exist_ok=True)
bg.convert('RGB').save(os.path.join(OUT, 'images', 'portrait.jpg'), quality=84, optimize=True)


def glyph(kind, color, size='60%'):
    if kind == 'diamond':
        body = f'<path d="M20 3 L37 20 L20 37 L3 20 Z" fill="none" stroke="{color}" stroke-width="2.5"/><circle cx="20" cy="20" r="4" fill="{color}"/>'
    elif kind == 'zig':
        body = f'<path d="M2 14 L11 26 L20 14 L29 26 L38 14" fill="none" stroke="{color}" stroke-width="3"/>'
    elif kind == 'dots':
        body = ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>' for x, y in ((10, 10), (30, 10), (10, 30), (30, 30)))
    else:
        body = f'<path d="M20 4 V36 M4 20 H36" stroke="{color}" stroke-width="3"/><circle cx="20" cy="20" r="7" fill="none" stroke="{color}" stroke-width="3"/>'
    return f'<svg width="{size}" height="{size}" viewBox="0 0 40 40" aria-hidden="true">{body}</svg>'


def square(k, n):
    """Une case de motif : i indigo, d losange, z zigzag, c croix, o points, y jaune, b bordeaux, p papier."""
    g3 = ['diamond', 'zig', 'dots']
    if k == 'i':
        return f'<div style="background:{IN}"></div>'
    if k in 'dzco':
        kind = {'d': 'diamond', 'z': 'zig', 'c': 'cross', 'o': 'dots'}[k]
        return f'<div class="sq" style="background:{IN}">{glyph(kind, YE)}</div>'
    if k == 'y':
        return f'<div class="sq" style="background:{YE}">{glyph(g3[n % 3], IN)}</div>'
    if k == 'b':
        return f'<div class="sq" style="background:{BU}">{glyph(g3[(n + 1) % 3], YE)}</div>'
    if k == 'p':
        return f'<div style="background:{PA}"></div>'
    return '<div></div>'


def strip(pattern):
    return '<div class="strip" aria-hidden="true">' + ''.join(square(k, i) for i, k in enumerate(pattern)) + '</div>'


ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#8B1A1A" stroke-width="2.6" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg>'
DASH = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#8C89A8" stroke-width="2.2" aria-hidden="true"><path d="M6 12h12"/></svg>'
PLAY = '<svg width="64" height="64" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 3 L37 20 L20 37 L3 20 Z" fill="none" stroke="#FFF56E" stroke-width="2"/><path d="M16 13 L27 20 L16 27 Z" fill="#FFF56E"/></svg>'

NAV = [
    ('a-propos.html', 'À propos'),
    ('programme.html', 'Programme'),
    ('tombola.html', 'Tombola &amp; jeux'),
    ('conferences.html', 'Conférences'),
    ('exposants.html', 'Exposants'),
    ('sponsors.html', 'Sponsors &amp; dons'),
    ('edition-2025.html', 'Édition 2025'),
]
ALL = [('index.html', 'Accueil'), ('billets.html', 'Billets')] + NAV + [('politique-de-confidentialite.html', 'Politique de confidentialité')]


def header(cur):
    links = ''.join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    mob = ''.join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in ALL[:-1])
    return f'''<header class="site-head">
<div class="head-in">
<a class="logo" href="index.html"><span class="logo-w">BAM'ART</span><span class="logo-s">by Bami Power</span></a>
<nav class="nav-links" aria-label="Menu principal">{links}</nav>
<a class="cta hide-sm" href="billets.html"{" aria-current=\"page\"" if cur == 'billets.html' else ""}>Billets{ARROW}</a>
<details class="menu-sm">
<summary aria-label="Ouvrir le menu"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FFF56E" stroke-width="2.4" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary>
<nav class="menu-panel" aria-label="Menu mobile">{mob}</nav>
</details>
</div>
</header>'''


def footer():
    plan = ''.join(f'<a href="{h}">{t}</a>' for h, t in ALL)
    return f'''<footer class="site-foot">
<div class="wrap foot-grid">
<div><p class="ft">Contact</p><p>{TEL}<br>appel et <a {WA}>WhatsApp</a><br>{MAIL}</p></div>
<div><p class="ft">Organisation</p><p>Association Bami Power Solidaire<br>Noisy-le-Grand</p></div>
<div><p class="ft">Suivre</p><p>Facebook : FestivalBamartOfficiel<br>Instagram : [compte à confirmer]</p></div>
<div><p class="ft">Plan du site</p><p class="plan">{plan}</p></div>
</div>
<p class="mega" aria-hidden="true">BAM'ART</p>
<p class="copy">© <span data-year>2026</span> Bami Power Solidaire · <a href="politique-de-confidentialite.html">Politique de confidentialité</a></p>
</footer>'''


def page(fname, title, search, cur, body):
    search = search.replace("Maquette de la page d'accueil du", "Le").replace('Maquette de la page', 'La page')
    body = body.replace('<p class="note', '<p data-dev class="note')
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{search}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;800;900&amp;family=Instrument+Serif:ital@0;1&amp;family=Inter+Tight:wght@200;300;400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={V}">
<script src="js/config.js?v={V}" defer></script>
<script src="js/main.js?v={V}" defer></script>
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
{header(cur)}
<main id="contenu">
{body}
</main>
{footer()}
</body>
</html>
'''
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write(html)


def hero(eyebrow, h1a, h1b, side, pattern, big=None):
    bigp = f'<p class="thin-big">{big}</p>' if big else ''
    return f'''<section class="page-hero">
<div class="wrap hero-in">
<div class="hero-t">
<p class="eyebrow">{eyebrow}</p>
<h1 class="h-page">{h1a}<span class="it-y">{h1b}</span></h1>
</div>
<div class="hero-side">{bigp}{side}</div>
</div>
{strip(pattern)}
</section>'''


def sec_title(a, b, side='', tag='h2', color='burg'):
    s = f'<div class="sec-side">{side}</div>' if side else ''
    return f'<div class="sec-head"><{tag} class="h-xl">{a}<span class="it-{color}">{b}</span></{tag}>{s}</div>'


def slot(label, cls='', style=''):
    return f'<div class="slot {cls}" style="{style}" role="img" aria-label="Emplacement photo : {label}"><span>{label}</span></div>'


def prog_rows(rows):
    out = '<div class="rows">'
    for num, t, d in rows:
        out += f'<div class="prog-row"><span class="num">{num}</span><span class="row-t">{t}</span><span class="row-d">{d}</span></div>'
    return out + '</div>'


# ---------------------------------------------------------------- Accueil
LOGO_ROW = ''.join(img('logos/' + f + '.jpg', 'Logo ' + n, 120, 120) for n, f in [
    ('Cindy Hair Shop', 'cindy-hair-shop'),
    ('DM et NG Apparts', 'dm-ng-apparts'), ('Cindy Fashion', 'cindy-fashion')])
CULT4 = ''.join(f'<figure>{img("culture/" + f + ".jpg", a, w, h)}<figcaption>{c}</figcaption></figure>' for f, a, w, h, c in [
    ('masque-elephant', 'Masque éléphant perlé', 632, 868, 'Masque éléphant'),
    ('tabouret-leopard', 'Tabouret sculpté au léopard', 419, 541, 'Tabouret au léopard'),
    ('tabouret-lion', 'Tabouret sculpté au lion', 485, 668, 'Tabouret au lion'),
    ('tabouret-araignee', 'Tabouret sculpté à l\'araignée', 623, 868, 'Tabouret à l\'araignée')])
MAP = ['iid..iyi', 'ib....id', 'd......i', 'i......y', 'y......i', 'ii.....b', 'd.....ii', 'iy...zdi', 'iiibiiiy']
cells = ''
for r, row in enumerate(MAP):
    for c, k in enumerate(row):
        n = r * 8 + c
        cells += square(k, n) if k != '.' else '<div></div>'
words = ['SYMPOSIUM', 'CUISINE DU PAYS', 'DÉFILÉ', 'TAMBOURS SACRÉS', 'TOMBOLA', 'NETWORKING', 'PARIS 13e']
mq = ''.join(f'<span>{w}<svg width="20" height="20" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 3 L37 20 L20 37 L3 20 Z" fill="#8B1A1A"/></svg></span>' for w in words * 2)

conf = [
    ('I.', 'Investir au pays, cultiver nos racines', 'Roberto Ngangoum', 'intervenants/roberto-ngangoum.jpg'),
    ('II.', 'Sortir et guérir d\'une relation toxique', 'Yvonne KT Tangly', 'intervenants/yvonne-kt-tangly.jpg'),
    ('III.', 'L\'inculturation au quotidien', 'Dr Nwambé Siake', 'intervenants/nwambe-siake.jpg'),
    ('IV.', 'Femme afro et entrepreneuriat', 'Merline Djounzo', 'intervenants/merline-djounzo.jpg'),
]
conf_cards = ''.join(f'''<a class="conf-card" href="conferences.html">
{img(pic, 'Portrait de ' + who, 400, 400, 'conf-img')}
<div class="conf-txt"><p class="roman">{n}</p><h3>{t}</h3><p class="muted">{who}</p></div>
</a>''' for n, t, who, pic in conf)

packs_home = ''
for name, desc, price, yellow in [('Standard', 'Entrée et tombola', '13€', False), ('Confort', 'Entrée, tombola, repas et boisson', '20€', False), ('Premium · tout compris', 'Entrée, tombola, 4 conférences, repas et boisson', '37€', True)]:
    packs_home += f'''<a class="stub{' stub-y' if yellow else ''}" href="billets.html">
<div class="stub-l"><p class="lab">{name}</p><p class="stub-d">{desc}</p></div>
<div class="stub-r"><span class="thin">{price}</span></div>
</a>'''

home = f'''<section class="home-hero">
<div class="hh">
<div class="hh-t">
<div>
<p class="eyebrow">Festival des cultures bamiléké &amp; caribéenne · Paris</p>
<h1 class="h-home">Racines <span class="it-y">&amp;</span> Richesses</h1>
<p class="hh-sub">le cœur bamiléké célébré</p>
</div>
<div class="hh-date"><p class="thin-xl">{DC}</p><p>Édition 2027<br>Paris 13e · {LIEU}<br>{HOR}</p></div>
<div class="btns"><a class="btn-y btn-lg" href="billets.html">Choisir mon pack{ARROW}</a><a class="btn-line-l btn-lg" href="programme.html">Le programme</a></div>
</div>
<div class="mosaic">
<div class="slides">
{img('portrait.jpg', "Femme bamiléké coiffée d'un foulard en pagne bleu et blanc", 630, 980, 'slide s1', eager=True)}
{p25('118', 'Invité en toghu, la tenue traditionnelle bamiléké brodée, à l\'édition 2025', 'slide s2', big=True)}
{p25('063', 'Deux invitées en tenue ndop bleu et blanc à l\'édition 2025', 'slide s3', big=True)}
</div>
<div class="mosaic-grid" aria-hidden="true">{cells}</div>
<div class="dots" aria-hidden="true"><span></span><span></span><span></span></div>
<button class="slides-pause" type="button" hidden aria-pressed="false">Pause</button>
</div>
</div>
</section>
<div class="marquee" aria-hidden="true"><div class="track">{mq}</div></div>

<section id="programme" class="wrap sec">
{sec_title('Le programme', ' d\'une journée', '<p>Gratuit pour les moins de 15 ans. Conférences de 11 h à 16 h, tombola tirée en public en fin d\'après-midi. <a href="programme.html">Le programme heure par heure</a></p>')}
{prog_rows([
    ('01', 'Symposium culturel', 'Quatre conférences sur l\'histoire, la culture et l\'investissement au pays. <a href="conferences.html">Voir les conférences</a>'),
    ('02', 'Cuisine du pays', 'Kondré, nkui, taro sauce jaune et vin de palme, aux stands de restauration.'),
    ('03', 'Défilé de mode', 'Tenues traditionnelles et créations modernes sur le même podium.'),
    ('04', 'Musique &amp; danses', 'Tambours sacrés et danses traditionnelles jusqu\'à la fin de la soirée.'),
    ('05', 'Tombola &amp; jeux', 'Un billet d\'avion et une semaine au pays bamiléké, des cosmétiques afro, des soins capillaires. <a href="tombola.html">Voir la tombola et les jeux</a>'),
    ('06', 'Networking business', 'Rencontrer les entrepreneurs et investisseurs de la diaspora.'),
])}
</section>

<section class="band-bu">
<div class="wrap sec story">
<div class="story-q">
<p class="eyebrow">Notre histoire</p>
<p class="quote">« Un lien vivant entre les fils et filles <span class="it-y">de l'Ouest-Cameroun. »</span></p>
</div>
<div class="story-t">
<p>Masques perlés, tambours sacrés, récits transmis de génération en génération : le festival réunit la communauté bamiléké d'Europe et tous ceux qui veulent la découvrir.</p>
<a class="link-y" href="a-propos.html">Découvrir l'association</a>
</div>
</div>
{strip('ipyibyipyibiypiybipiybip')}
</section>


<section class="wrap sec flyer-sec">
<div class="flyer-wrap">
<div class="flyer" data-affiche><span>L'affiche 2027<br>arrive bientôt</span></div>
<div class="flyer-t">
<p class="kicker">L'affiche 2027</p>
<h2 class="h-md">Partagez l'affiche autour de vous</h2>
<p>Le flyer officiel du festival, à télécharger et à envoyer sur WhatsApp ou sur les réseaux.</p>
<div class="btns"><a class="btn-i" href="#" data-href="{{affiche}}" data-download data-soon="Affiche bientôt disponible"><span class="lbl">Télécharger l'affiche</span></a><a class="btn-line" href="programme.html">Voir le programme</a></div>
<p class="note">Emplacement prévu : le fichier de l'affiche est à fournir par l'association.</p>
</div>
</div>
</section>
<section class="wrap sec">
{sec_title('Tambours', ' de savoir', '<a class="link-i" href="conferences.html">Les 4 conférences</a>')}
<div class="conf-grid">{conf_cards}</div>
<p class="note">Intervenants 2025, à remplacer par ceux de 2027.</p>
</section>

<section class="band-in">
<div class="wrap sec">
{sec_title('Votre ', 'pack', '<a class="link-y" href="billets.html">Tous les billets</a>', color='y')}
<div class="stub-grid">{packs_home}</div>
<p class="note-l">Tarifs de l'édition 2025, à confirmer pour 2027.</p>
</div>
</section>

<section class="split">
<div class="split-y">
<p class="kicker">Exposants</p>
<h2 class="h-md">Votre stand face à 1 000 visiteurs</h2>
<p>De 1,28 m² à 5,12 m², à partir de 280 €.</p>
<a class="btn-i" href="exposants.html">Réserver un stand</a>
</div>
<div class="split-p">
<p class="kicker">Ils nous soutiennent</p>
<div class="logo-row">{LOGO_ROW}</div>
<a class="link-i" href="sponsors.html">Devenir sponsor</a>
</div>
</section>

<section class="wrap sec">
{sec_title('Édition ', '2025', '<a class="link-i" href="edition-2025.html">Toutes les photos</a>')}
<div class="ed-grid">
<a class="ed-item" href="edition-2025.html" style="grid-column:span 2;grid-row:span 2">{p25('056', 'La salle pleine pendant l\'édition 2025', big=True)}</a>
<div class="sq" style="background:{IN}">{glyph('diamond', YE, '50%')}</div>
<a class="ed-item" href="edition-2025.html">{p25('036', 'Les intervenants réunis sur la scène en 2025')}</a>
<a class="ed-item" href="edition-2025.html">{p25('045', 'Stand de jus et de produits du pays en 2025')}</a>
<div class="sq" style="background:{BU}">{glyph('zig', YE, '60%')}</div>
</div>
</section>'''
page('index.html', "Bam'Art 2027 · Accueil",
     "Maquette de la page d'accueil du festival Bam'Art 2027 à Paris, festival des cultures bamiléké et caribéenne organisé par Bami Power Solidaire. Programme, conférences, packs de billets, exposants, sponsors et photos de l'édition 2025.",
     'index.html', home)

# ---------------------------------------------------------------- Billets
def ticket(roman, name, band_bg, gl, feats, price, yellow=False, badge='', key=''):
    lis = ''.join(f'<li class="{"" if ok else "off"}">{CHECK if ok else DASH}<span>{t}</span></li>' for t, ok in feats)
    b = f'<span class="badge">{badge}</span>' if badge else ''
    return f'''<div class="ticket{' ticket-y' if yellow else ''}">
<div class="t-band" style="background:{band_bg}" aria-hidden="true">{glyph(gl, YE, '54')}</div>
<div class="t-mid"><div class="t-name"><span class="roman">{roman}</span><h3>{name}</h3>{b}</div><ul class="feats">{lis}</ul></div>
<div class="t-stub"><p class="lab-s">Bam'Art 2027 · pack {roman.rstrip('.')}</p><p class="thin-price">{price}</p>{pay(key, 'Acheter ce pack')}</div>
</div>'''

F = ['Entrée, exposants, défilé, spectacles', 'Tombola', '4 conférences', 'Repas et boisson']
tickets = (ticket('I.', 'Standard', IN, 'diamond', list(zip(F, [1, 1, 0, 0])), '13€', key='standard')
           + ticket('II.', 'Confort', BU, 'zig', list(zip(F, [1, 1, 0, 1])), '20€', key='confort')
           + ticket('III.', 'Medium', IN, 'dots', list(zip(F, [1, 1, 1, 0])), '30€', key='medium')
           + ticket('IV.', 'Premium', BU, 'cross', list(zip(F, [1, 1, 1, 1])), '37€', True, 'Tout compris', 'premium'))

carte = ''.join(f'''<div class="carte-row"><span class="row-t">{t}</span><span class="row-d">{d}</span><span class="thin-mid">{p}</span>{pay(k, "Acheter", "btn-line", False)}</div>'''
                for t, d, p, k in [('Entrée simple', 'Exposants, défilé, spectacles et animations enfants', '10€', 'entree'),
                                ('Entrée + conférences', 'L\'entrée et les 4 conférences', '29€', 'entree-conferences'),
                                ('Tombola seule', 'Un ticket pour le tirage au sort', '3€', 'tombola')])

M = {'Entrée, exposants, défilé, spectacles': [1, 1, 1, 1], 'Tombola': [1, 1, 1, 1], '4 conférences': [0, 0, 1, 1], 'Repas et boisson': [0, 1, 0, 1]}
trs = ''
for k, v in M.items():
    tds = ''.join(f'<td{" class=\"hl\"" if i == 3 else ""}>{CHECK if x else DASH}<span class="sr">{"inclus" if x else "non inclus"}</span></td>' for i, x in enumerate(v))
    trs += f'<tr><th scope="row">{k}</th>{tds}</tr>'

billets = hero('Billetterie · édition 2027', 'Billets', ' &amp; packs',
               f'<p>Paris 13e · {LIEU} · {HOR}<br>Gratuit pour les moins de 15 ans.<br>Billet envoyé par e-mail après le paiement.</p>',
               'iyicbioiiyoiibicydiibdio', DC) + f'''
<section class="wrap sec-t">
{sec_title('Quatre ', 'façons', '<p>Tarifs de l\'édition 2025, à confirmer pour 2027.</p>')}
<div class="tickets">{tickets}</div>
</section>
<section class="wrap sec-s">
<h2 class="h-md2">À la <span class="it-burg">carte</span></h2>
<div class="rows">{carte}</div>
</section>
<section class="wrap sec-s">
<h2 class="h-md2">Comparer</h2>
<div class="tscroll"><table class="t">
<thead><tr><th scope="col">Inclus dans le pack</th><th scope="col">Standard 13€</th><th scope="col">Confort 20€</th><th scope="col">Medium 30€</th><th scope="col" class="hl">Premium 37€</th></tr></thead>
<tbody>{trs}</tbody></table></div>
</section>
<section id="paiement" class="split3">
<div style="background:{YE}"><p class="kicker">Paiement</p><p>Chaque bouton ouvre la page de paiement sécurisée du pack. Le billet arrive ensuite par e-mail.</p></div>
<div style="background:{BU};color:{PA}"><p class="kicker" style="color:{YE}">Tombola</p><p>Tirage en public en fin d'après-midi : un billet d'avion et une semaine au pays bamiléké, des cosmétiques afro, des soins capillaires. <a href="tombola.html" style="color:{YE}">La tombola et les jeux</a></p></div>
<div style="background:{PA}"><p class="kicker">Une question</p><p><a {WA}>WhatsApp</a> au {TEL}. Billets aussi en vente à l'entrée.</p></div>
</section>'''
page('billets.html', "Bam'Art 2027 · Billets & packs",
     "Maquette de la page billetterie du festival Bam'Art 2027 : quatre packs (Standard, Confort, Medium, Premium), billets à la carte, tableau comparatif et informations de paiement.",
     'billets.html', billets)

# ---------------------------------------------------------------- À propos
apropos = hero("L'association", 'À propos', " de Bam'Art",
               '<p>Un festival organisé par l\'association Bami Power Solidaire, basée à Noisy-le-Grand.</p>',
               'ibiyidiizibyiioiyibicyii') + f'''
<section class="wrap sec">
<div class="two">
<p class="quote-i">« Un lien vivant entre les fils et filles de l'Ouest-Cameroun. »</p>
<div class="prose">
<p>Bami Power Solidaire rassemble des ressortissants de l'Ouest-Cameroun, Bamiléké et Grassfield, installés en France. L'association organise Bam'Art pour faire connaître la culture bamiléké, garder le lien entre les générations nées ici et là-bas, et ouvrir la fête à tous ceux qui veulent la découvrir.</p>
<p>Le festival mêle traditions et vie d'aujourd'hui : on y écoute des conférences sur l'investissement au pays, on y mange la cuisine de l'Ouest, on y danse au son des tambours sacrés.</p>
<p class="note">Texte à relire et compléter par l'association.</p>
</div>
</div>
</section>
<section class="band-in">
<div class="wrap sec">
{sec_title('Ce que l\'on ', 'transmet', color='y')}
<div class="rows rows-l">
<div class="prog-row"><span class="num">01</span><span class="row-t">Les danses sacrées</span><span class="row-d">Rythmées par les tambours, elles accompagnent les grands moments de la chefferie.</span></div>
<div class="prog-row"><span class="num">02</span><span class="row-t">Le textile</span><span class="row-d">Le ndop bleu et blanc, les broderies et les tissus portés au défilé.</span></div>
<div class="prog-row"><span class="num">03</span><span class="row-t">La parole</span><span class="row-d">Contes, proverbes et récits transmis à l'oral d'une génération à l'autre.</span></div>
<div class="prog-row"><span class="num">04</span><span class="row-t">La sculpture</span><span class="row-d">Tabourets, masques perlés et figures de la royauté bamiléké.</span></div>
</div>
<div class="cult4">{CULT4}</div>
</div>
</section>
<section class="wrap sec">
{sec_title('Pour ', 'qui ?')}
<div class="cards3">
<div class="card">{p25('049', 'Le public de l\'édition 2025 en tenues traditionnelles', 'card-img')}<div class="card-g" style="background:{IN}">{glyph('diamond', YE, '44')}</div><h3>La communauté bamiléké</h3><p>Les familles de France et d'Europe qui veulent se retrouver et transmettre à leurs enfants.</p></div>
<div class="card">{p25('043', 'Échanges autour d\'un stand pendant l\'édition 2025', 'card-img')}<div class="card-g" style="background:{BU}">{glyph('zig', YE, '44')}</div><h3>Les entrepreneurs</h3><p>Ceux qui veulent investir au pays ou rencontrer la diaspora, aux conférences et au networking.</p></div>
<div class="card">{p25('113', 'Deux visiteuses devant le décor du festival en 2025', 'card-img')}<div class="card-g" style="background:{YE}">{glyph('dots', IN, '44')}</div><h3>Tous les curieux</h3><p>Aucune origine requise pour venir goûter, écouter et danser. Gratuit pour les moins de 15 ans.</p></div>
</div>
</section>
<section class="split">
<div class="split-p split-img">{img('association/bami-power-solidaire.jpg', 'Membres de l\'association Bami Power Solidaire', 813, 444)}</div>
<div class="split-y">
<p class="kicker">Nous écrire</p>
<h2 class="h-md">Rejoindre l'association ou aider le jour J</h2>
<p>Appel et WhatsApp : {TEL}<br>E-mail : {MAIL}</p>
<a class="btn-i" {WA}>Écrire sur WhatsApp</a>
</div>
</section>'''
page('a-propos.html', "Bam'Art 2027 · À propos",
     "Maquette de la page À propos du festival Bam'Art : l'association Bami Power Solidaire de Noisy-le-Grand, ce que le festival transmet de la culture bamiléké et à qui il s'adresse.",
     'a-propos.html', apropos)

# ---------------------------------------------------------------- Conférences
talks = [
    ('I.', '[11 h 00]', 'Investir au pays, cultiver nos racines, récolter l\'avenir', 'Roberto Ngangoum', 'Chef d\'entreprise à Paris, coach en e-commerce et entrepreneuriat.', 'Par où commencer quand on veut lancer un projet à l\'Ouest-Cameroun depuis la France.', 'conferences/1-investir.jpg'),
    ('II.', '[12 h 15]', 'Briser les chaînes, retrouver sa force', 'Yvonne KT Tangly', 'Coach en développement personnel.', 'Sortir et guérir d\'une relation toxique.', 'conferences/2-briser-les-chaines.jpg'),
    ('III.', '[14 h 00]', 'L\'inculturation au quotidien', 'Dr Nwambé Siake', 'Médiateur linguistique et culturel, auteur.', 'Vivre sa foi et ses traditions dans la même journée.', 'conferences/3-inculturation.jpg'),
    ('IV.', '[15 h 00]', 'Femme afro et entrepreneuriat', 'Merline Djounzo', 'Fondatrice de Cindy Fashion Paris et de l\'Académie du Cheveu Afro.', 'Créer et faire grandir son entreprise quand on est une femme afro à Paris.', 'conferences/4-femme-afro.jpg'),
]
talk_html = ''
for i, (n, h, t, who, role, d, pic) in enumerate(talks):
    talk_html += f'''<article class="talk{' talk-alt' if i % 2 else ''}">
{img(pic, 'Illustration de la conférence ' + t, 900, 560, 'talk-img')}
<div class="talk-t">
<div class="talk-top"><span class="roman-l">{n}</span><span class="time">{h}</span></div>
<h3>{t}</h3>
<div class="who-row">{img(conf[i][3], 'Portrait de ' + who, 120, 120, 'who-img')}<p class="who">{who}</p></div>
<p class="muted">{role}</p>
<p class="talk-d">{d}</p>
</div>
</article>'''
confp = hero('Symposium culturel', 'Tambours', ' de savoir',
             '<p>Investir, comprendre et célébrer l\'héritage bamiléké.<br>Quatre conférences de 11 h à 16 h.</p>',
             'iidiyiibiioiyicibiiziyib') + f'''
<section class="wrap sec">
{sec_title('Le ', 'symposium', '<p>Intervenants et sujets 2025, à remplacer par ceux de 2027. Horaires à confirmer.</p>')}
<div class="talks">{talk_html}</div>
<h2 class="h-md2 pstrip-t">Le symposium 2025 <span class="it-burg">en images</span></h2>
{pstrip([('036', 'Les intervenants réunis sur la scène', ''), ('053', 'Le public pendant le symposium', ''), ('050', 'Le public attentif dans la salle', ''), ('124', 'Prise de parole sur scène', '')], 'conf', False)}
</section>
<section class="band-in">
<div class="wrap sec">
{sec_title('Assister aux ', 'conférences', color='y')}
<div class="stub-grid">
<a class="stub" href="billets.html"><div class="stub-l"><p class="lab">Entrée + conférences</p><p class="stub-d">L'entrée et les 4 conférences</p></div><div class="stub-r"><span class="thin">29€</span></div></a>
<a class="stub" href="billets.html"><div class="stub-l"><p class="lab">Medium</p><p class="stub-d">Entrée, tombola et 4 conférences</p></div><div class="stub-r"><span class="thin">30€</span></div></a>
<a class="stub stub-y" href="billets.html"><div class="stub-l"><p class="lab">Premium · tout compris</p><p class="stub-d">Avec le repas et la boisson</p></div><div class="stub-r"><span class="thin">37€</span></div></a>
</div>
<p class="note-l">Tarifs de l'édition 2025, à confirmer pour 2027.</p>
</div>
</section>'''
page('conferences.html', "Bam'Art 2027 · Conférences",
     "Maquette de la page Conférences du festival Bam'Art : le symposium Tambours de savoir, quatre conférences sur l'investissement au pays, le développement personnel, l'inculturation et l'entrepreneuriat des femmes afro.",
     'conferences.html', confp)

# ---------------------------------------------------------------- Programme
timeline = [
    ('[10 h 00]', 'Ouverture des portes', 'Accueil des visiteurs, stands des exposants et restauration ouverts toute la journée.', None),
    ('11 h à 16 h', 'Symposium culturel', 'Quatre conférences sur l\'investissement au pays, le développement personnel, l\'inculturation et l\'entrepreneuriat.', 'conferences.html'),
    ('[12 h 00]', 'Cuisine du pays', 'Kondré, nkui, taro sauce jaune et vin de palme aux stands de restauration.', '#table'),
    ('[15 h 00]', 'Défilé de mode', 'Tenues traditionnelles et créations modernes sur le même podium.', None),
    ('[17 h 00]', 'Tirage de la tombola', 'Tirage en public : un billet d\'avion et une semaine au pays bamiléké, des cosmétiques afro, des soins capillaires.', 'tombola.html'),
    ('[18 h 00]', 'Musique &amp; danses', 'Tambours sacrés et danses traditionnelles jusqu\'à la fermeture.', None),
    ('Toute la journée', 'Networking business', 'Rencontrer les entrepreneurs et investisseurs de la diaspora.', None),
]
tl = '<div class="rows">'
for h, t, d, link in timeline:
    more = f' <a href="{link}">{ {"conferences.html": "Voir les conférences", "tombola.html": "Voir la tombola et les jeux"}.get(link, "Voir les plats") }</a>' if link else ''
    tl += f'<div class="prog-row"><span class="time-row">{h}</span><span class="row-t">{t}</span><span class="row-d">{d}{more}</span></div>'
tl += '</div>'
dishes = ['Kondré', 'Nkui', 'Taro sauce jaune', 'Plantains frits', 'Fufu de maïs', 'Vin de palme']
dish_html = ''.join(f'<div class="dish"><span class="dish-g">{glyph(["diamond", "zig", "dots", "cross"][i % 4], BU, "28")}</span><span>{d}</span></div>' for i, d in enumerate(dishes))
progp = hero('La journée du festival', 'Programme', ' de la journée',
             f'<p>{DL} · Paris 13e · {LIEU}<br>Gratuit pour les moins de 15 ans.</p>',
             'yiibidiiyzibiioyidibiiyc', DC) + f'''
<section class="wrap sec">
{sec_title('Heure ', 'par heure', '<p>Horaires de l\'édition 2025 et horaires à confirmer entre crochets.</p>')}
{tl}
<h2 class="h-md2 pstrip-t">La journée 2025 <span class="it-burg">en images</span></h2>
{pstrip([('036', 'Les intervenants du symposium sur scène', 'Le symposium'), ('045', 'Un stand de jus et de produits du pays', 'Les stands'), ('090', 'Invités en tenues traditionnelles', 'Les tenues'), ('120', 'Remise d\'une distinction sur scène', 'La scène')], 'prog')}
</section>
<section id="table" class="band-bu">
<div class="wrap sec">
{sec_title('La cuisine ', 'de l\'Ouest', '<p style="color:#F3DCDC">Les plats servis aux stands de restauration du festival.</p>', color='y')}
<div class="dishes">{dish_html}</div>
</div>
{strip('iyipbiyiipybiyipiybpiyib')}
</section>
<section class="wrap sec flyer-sec">
<div class="flyer-wrap">
<div class="flyer" data-affiche><span>L'affiche 2027<br>arrive bientôt</span></div>
<div class="flyer-t">
<p class="kicker">L'affiche</p>
<h2 class="h-md">Tout le programme sur une page</h2>
<p>L'affiche reprend la date, le lieu et les temps forts de la journée.</p>
<div class="btns"><a class="btn-i" href="#" data-href="{{affiche}}" data-download data-soon="Affiche bientôt disponible"><span class="lbl">Télécharger l'affiche</span></a><a class="btn-line" href="billets.html">Choisir mon pack</a></div>
<p class="note">Fichier de l'affiche à fournir par l'association.</p>
</div>
</div>
</section>'''
page('programme.html', "Bam'Art 2027 · Programme",
     "Maquette de la page Programme du festival Bam'Art 2027 : la journée heure par heure (conférences, cuisine, défilé, tombola, musique et danses, networking), les plats de l'Ouest et l'affiche officielle.",
     'programme.html', progp)

# ---------------------------------------------------------------- Sponsors
sp = [('Cindy Hair Shop', 'Produits capillaires', 'cindy-hair-shop', 220, 213), ('DM &amp; NG Apparts', 'Immobilier à Bafoussam', 'dm-ng-apparts', 472, 416), ('Cindy Fashion', 'Mode, Paris', 'cindy-fashion', 302, 278)]
sp_html = ''.join(f'''<div class="logo-card">
<div class="logo-slot">{img("logos/" + f + ".jpg", "Logo " + n, w, h)}</div>
<div class="logo-t"><h3>{n}</h3><p class="muted">{d}</p></div>
</div>''' for n, d, f, w, h in sp)
spons = hero('Partenaires et donateurs', 'Sponsors', ' &amp; donateurs',
             '<p>Merci aux entreprises, aux médias et aux donateurs qui font vivre le festival.</p><p style="margin-top:14px"><a class="link-y" href="#donateurs">Voir les donateurs</a></p>',
             'ibiiyidiibozyiiibdiiyibi') + f'''
<section class="wrap sec">
{sec_title('Ils nous ', 'soutiennent', '<p>Les partenaires de l\'édition 2025.</p>')}
<div class="logo-grid">{sp_html}</div>
</section>
<section id="devenir" class="split">
<div class="split-y">
<p class="kicker">Devenir sponsor</p>
<h2 class="h-md">Votre marque devant 1 000 visiteurs</h2>
<p>Les formules de partenariat se discutent directement avec l'association.</p>
<p>E-mail : {MAIL}<br>Appel et WhatsApp : {TEL}</p>
<a class="btn-i" {WA}>Écrire sur WhatsApp</a>
</div>
<div class="split-p">
<p class="kicker">Ce que voient les visiteurs</p>
{prog_rows([('01', 'Le site', 'Logo et lien sur la page Sponsors.'), ('02', 'Le jour J', 'Présence sur place, selon la formule.'), ('03', 'Les réseaux', 'Mention sur Facebook et Instagram.')])}
<p class="note">Contreparties à confirmer par l'association.</p>
</div>
</section>
<section id="donateurs" class="band-in">
<div class="wrap sec">
{sec_title('Nos ', 'donateurs', '<p>Les personnes et familles qui ont fait un don. Noms affichés avec leur accord.</p>', color='y')}
<div class="don-grid">
<div class="don"><span class="don-g">{glyph("diamond", YE, "26")}</span><span>[Donateur 1]</span></div><div class="don"><span class="don-g">{glyph("zig", YE, "26")}</span><span>[Donateur 2]</span></div><div class="don"><span class="don-g">{glyph("dots", YE, "26")}</span><span>[Donateur 3]</span></div><div class="don"><span class="don-g">{glyph("cross", YE, "26")}</span><span>[Donateur 4]</span></div><div class="don"><span class="don-g">{glyph("diamond", YE, "26")}</span><span>[Donateur 5]</span></div><div class="don"><span class="don-g">{glyph("zig", YE, "26")}</span><span>[Donateur 6]</span></div><div class="don"><span class="don-g">{glyph("dots", YE, "26")}</span><span>[Donateur 7]</span></div><div class="don"><span class="don-g">{glyph("cross", YE, "26")}</span><span>[Donateur 8]</span></div>
</div>
<div class="don-cta">
<div><p class="kicker" style="color:{YE}">Faire un don</p><p>Chaque don aide à payer la salle, le son et l'accueil des enfants. Montant libre.</p></div>
{pay('don', 'Faire un don', 'btn-y btn-lg')}
</div>
</div>
</section>'''
page('sponsors.html', "Bam'Art 2027 · Sponsors & donateurs",
     "Maquette de la page Sponsors et donateurs du festival Bam'Art : les trois partenaires de l'édition 2025, le contact pour devenir sponsor, la liste des donateurs et le bouton pour faire un don.",
     'sponsors.html', spons)

# ---------------------------------------------------------------- Exposants
def stand(roman, name, price, size, dims, faces, band, gl, yellow=False, extra='', key=''):
    return f'''<div class="ticket{' ticket-y' if yellow else ''}">
<div class="t-band" style="background:{band}" aria-hidden="true">{glyph(gl, YE, '54')}</div>
<div class="t-mid"><div class="t-name"><span class="roman">{roman}</span><h3>{name}</h3></div>
<ul class="feats"><li>{CHECK}<span>{size}</span></li><li>{CHECK}<span>{dims}</span></li><li>{CHECK}<span>{faces}</span></li>{extra}</ul></div>
<div class="t-stub"><p class="lab-s">Stand exposant · 2027</p><p class="thin-price">{price}</p>{pay(key, 'Réserver ce stand')}</div>
</div>'''

expo_names = [("Mary's Cake Factory", 'marys-cake-factory'), ('C.A.Z en cuisine', 'caz-en-cuisine'), ("Coop's Community", 'coops-community'), ('Iliko', 'iliko'), ('IYU', 'iyu'),
              ('Laura Loudjop', 'laura-loudjop'), ('Blessing Grace', 'blessing-grace'), ('Bameso', 'bameso'), ('Cindy Fashion', 'cindy-fashion')]
expo_html = ''.join(f'<div class="expo"><div class="expo-sq">{img("exposants/" + f + ".jpg", "Logo " + n, 120, 120)}</div><span>{n}</span></div>' for n, f in expo_names)
expos = hero('Exposants 2027', 'Exposants', ' votre stand',
             '<p>Environ 1 000 visiteurs sur la journée (chiffre annoncé en 2025).<br>Restauration, mode, beauté, services.</p>',
             'iyidiibioyiizibiyidiibic') + f'''
<section class="wrap sec-t">
{sec_title('Trois ', 'tailles', '<p>Tarifs de l\'édition 2025, à confirmer pour 2027.</p>')}
<div class="tickets">
{stand('I.', 'Start', '280€', '1,28 m²', '160 x 80 cm', '1 face ouverte', IN, 'diamond', key='stand-start')}
{stand('II.', 'Medium', '360€', '2,7 m²', '210 x 130 cm', '2 faces ouvertes', BU, 'zig', key='stand-medium')}
{stand('III.', 'Premium', '420€', '5,12 m²', '[dimensions à confirmer]', '2 faces ouvertes', BU, 'cross', True, '<li>' + CHECK + '<span>Les emplacements les plus visibles</span></li>', 'stand-premium')}
</div>
</section>
<section id="reserver" class="band-in">
<div class="wrap sec">
{sec_title('Réserver en ', '3 étapes', color='y')}
<div class="rows rows-l">
<div class="prog-row"><span class="num">01</span><span class="row-t">Choisir le stand</span><span class="row-d">Et le payer en ligne, par carte ou PayPal.</span></div>
<div class="prog-row"><span class="num">02</span><span class="row-t">Remplir le formulaire</span><span class="row-d">Nom de la marque, activité, besoins en électricité. Il remplace le contrat papier à imprimer et photographier.</span></div>
<div class="prog-row"><span class="num">03</span><span class="row-t">Recevoir la confirmation</span><span class="row-d">Par e-mail, avec l'emplacement et l'heure d'installation.</span></div>
</div>
<p class="note-l">Proposition pour le nouveau site, à valider par l'association.</p>
</div>
</section>
<section class="wrap sec">
{sec_title('Exposants ', '2025', '<p>Neuf marques étaient présentes.</p>')}
<div class="expo-grid">{expo_html}</div>
<h2 class="h-md2 pstrip-t">Les stands <span class="it-burg">en 2025</span></h2>
{pstrip([(n, 'Stand d\'exposant à l\'édition 2025', '') for n in ['020', '023', '025', '032', '034', '048', '059', '062']], 'expo', False)}
</section>'''
page('exposants.html', "Bam'Art 2027 · Exposants",
     "Maquette de la page Exposants du festival Bam'Art : trois tailles de stand (Start 280 €, Medium 360 €, Premium 420 €), la réservation en trois étapes et les neuf exposants de l'édition 2025.",
     'exposants.html', expos)

# ---------------------------------------------------------------- Tombola & jeux
lots = [('I.', 'Un billet d\'avion et une semaine au pays bamiléké', 'Le gros lot de l\'édition 2025.', BU, 'diamond'),
        ('II.', 'Des cosmétiques afro', 'Lots offerts en 2025.', IN, 'zig'),
        ('III.', 'Des soins capillaires', 'Lots offerts en 2025.', IN, 'dots'),
        ('IV.', '[Lot à compléter]', '[Description et partenaire qui offre le lot]', BU, 'cross')]
lots_html = ''.join(f'''<div class="lot"><div class="lot-g" style="background:{bg}">{glyph(g, YE, '46')}</div>
<div><p class="roman">{n}</p><h3>{t}</h3><p class="muted">{d}</p></div></div>''' for n, t, d, bg, g in lots)
jeux = [('[Jeu 1]', '[Nom du jeu, à qui il s\'adresse, ce qu\'on gagne]', 'diamond', IN),
        ('[Jeu 2]', '[Nom du jeu, à qui il s\'adresse, ce qu\'on gagne]', 'zig', BU),
        ('[Jeu 3]', '[Nom du jeu, à qui il s\'adresse, ce qu\'on gagne]', 'dots', YE)]
jeux_html = ''.join(f'''<div class="card"><div class="card-g" style="background:{bg}">{glyph(g, IN if bg == YE else YE, '44')}</div><h3>{t}</h3><p>{d}</p></div>''' for t, d, g, bg in jeux)
tomb = hero('Pendant le festival', 'Tombola', ' &amp; jeux',
            f'<p>Tirage en public en fin d\'après-midi.<br>Ticket à 3 € (tarif 2025, à confirmer) ou inclus dans tous les packs.</p>',
            'iybiidiyziibioyidiibyizi', DC) + f'''
<section class="wrap sec">
{sec_title('Les ', 'lots', '<p>Les lots de l\'édition 2025. Ceux de 2027 sont annoncés au fil des partenariats.</p>')}
<div class="lots">{lots_html}</div>
<p class="note">Lots 2027 à confirmer par l'association.</p>
</section>
<section class="band-in">
<div class="wrap sec">
{sec_title('Participer en ', '3 étapes', color='y')}
<div class="rows rows-l">
<div class="prog-row"><span class="num">01</span><span class="row-t">Prendre un ticket</span><span class="row-d">En ligne, à l\'unité, ou avec n\'importe quel pack : la tombola est incluse dans les quatre.</span></div>
<div class="prog-row"><span class="num">02</span><span class="row-t">Garder son numéro</span><span class="row-d">Le numéro du ticket est celui qui sera tiré au sort.</span></div>
<div class="prog-row"><span class="num">03</span><span class="row-t">Assister au tirage</span><span class="row-d">En public, sur la scène, en fin d\'après-midi : [heure du tirage].</span></div>
</div>
<div class="tomb-cta">
{pay('tombola', 'Acheter un ticket de tombola', 'btn-y btn-lg')}
<a class="btn-line-l btn-lg" href="billets.html">Voir les packs</a>
</div>
</div>
</section>
<section class="wrap sec">
{sec_title('Les ', 'jeux', '<p>Des animations pour petits et grands pendant toute la journée.</p>')}
<div class="cards3">{jeux_html}</div>
<p class="note">Liste des jeux à fournir par l'association.</p>
</section>
<section class="split">
<div class="split-y">
<p class="kicker">Règlement</p>
<h2 class="h-md">Ce qu\'il faut savoir</h2>
{prog_rows([('01', 'Tirage', '[Date, heure et lieu du tirage]'), ('02', 'Présence', '[Faut-il être présent pour gagner ?]'), ('03', 'Remise des lots', '[Comment et jusqu\'à quand récupérer son lot]')])}
<p class="note">Règlement complet à fournir par l\'association.</p>
</div>
<div class="split-p split-img">{p25('049', 'Le public de l\'édition 2025 dans la salle du festival')}</div>
</section>'''
page('tombola.html', "Bam'Art 2027 · Tombola & jeux",
     "La page Tombola et jeux du festival Bam'Art 2027 : les lots, comment participer, les jeux de la journée et le règlement.",
     'tombola.html', tomb)

# ---------------------------------------------------------------- Politique de confidentialité
pol_secs = [
    ('Qui traite vos données', 'L\'association Bami Power Solidaire, [adresse du siège], [numéro RNA]. Contact : ' + MAIL + '.'),
    ('Les données collectées', 'À l\'achat d\'un billet : nom, prénom, e-mail. À la réservation d\'un stand : nom de la marque, nom du contact, e-mail, téléphone. Les données de carte bancaire sont saisies chez le prestataire de paiement et ne passent pas par le site.'),
    ('Pourquoi', 'Envoyer les billets, gérer les stands, répondre aux messages et, si vous l\'acceptez, vous prévenir de la prochaine édition.'),
    ('Combien de temps', '[Durée de conservation à compléter].'),
    ('Qui les reçoit', 'Les membres de l\'association chargés du festival et les prestataires techniques : [prestataire de paiement], [hébergeur du site].'),
    ('Cookies', '[Liste des cookies et de la mesure d\'audience à compléter].'),
    ('Vos droits', 'Vous pouvez demander l\'accès à vos données, leur correction ou leur suppression, et vous opposer à leur utilisation, en écrivant à l\'adresse ci-dessus. Vous pouvez aussi saisir la CNIL.'),
]
pol_html = ''.join(f'<div class="pol"><p class="num">{i + 1:02d}</p><div><h2 class="h-sm">{t}</h2><p>{d}</p></div></div>' for i, (t, d) in enumerate(pol_secs))
pol = hero('Mentions', 'Politique', ' de confidentialité',
           '<p>Texte à valider par l\'association.<br>Dernière mise à jour : [date].</p>',
           'iiiyiiiibiiiiiiziiiiyiii') + f'''
<section class="wrap sec">
<div class="pol-wrap">
<p class="lead">Cette page explique quelles données le site du festival Bam'Art collecte, pourquoi, et comment exercer vos droits. Les passages entre crochets sont à compléter.</p>
{pol_html}
</div>
</section>'''
page('politique-de-confidentialite.html', "Bam'Art 2027 · Politique de confidentialité",
     "Maquette de la page Politique de confidentialité du festival Bam'Art : responsable du traitement, données collectées, finalités, destinataires, cookies et droits des visiteurs, avec les passages à compléter.",
     'politique-de-confidentialite.html', pol)

# ---------------------------------------------------------------- Édition 2025
G = [  # (type, colonne, ligne, couleur ou motif) sur une grille 6 x 6 sans trou
    ('p', '1 / 3', '1 / 3', '#DCD5F2'), ('g', '3', '1', 'diamond'), ('p', '4', '1', '#FBEFB0'), ('p', '5 / 7', '1', '#E9DDD0'),
    ('p', '3 / 5', '2', '#FBEFB0'), ('b', '5', '2', 'zig'), ('p', '6', '2 / 4', '#DCD5F2'),
    ('y', '1', '3', 'dots'), ('p', '2', '3', '#E9DDD0'), ('p', '3 / 6', '3 / 5', '#DCD5F2'),
    ('p', '1 / 3', '4', '#FBEFB0'), ('g', '6', '4', 'cross'),
    ('p', '1', '5', '#E9DDD0'), ('b', '2', '5', 'diamond'), ('p', '3 / 5', '5', '#FBEFB0'), ('p', '5 / 7', '5 / 7', '#E9DDD0'),
    ('p', '1 / 3', '6', '#DCD5F2'), ('y', '3', '6', 'zig'), ('p', '4', '6', '#E9DDD0'),
]
GAL = [('065', 'Trois invités en tenue ndop devant le décor du festival'), ('118', 'Invité en toghu brodé'),
       ('056', 'La salle pleine pendant la journée'), ('030', 'Les allées des exposants'), ('103', 'Invitée en robe à motifs ndop'),
       ('136', 'Portrait d\'une invitée en tenue bamiléké'), ('120', 'Remise d\'une distinction sur scène'),
       ('053', 'Le public pendant le symposium'), ('143', 'Invité en grand boubou bleu'), ('123', 'Les lauréats sur scène'),
       ('084', 'Invitée devant le panneau de bienvenue'), ('058', 'Stand de plantes et de produits frais'), ('127', 'Remise de diplôme sur scène')]
gal = ''
k = 0
for t, col, row, v in G:
    st = f'grid-column:{col};grid-row:{row};'
    if t == 'p':
        n, alt = GAL[k]
        k += 1
        big = '/' in col or '/' in row
        gal += f'<div class="gal-item" style="{st}">{p25(n, alt, big=bool(big), lb="gal")}</div>'
    else:
        bgc, ink = {'g': (IN, YE), 'b': (BU, YE), 'y': (YE, IN)}[t]
        gal += f'<div class="sq" style="{st}background:{bgc}" aria-hidden="true">{glyph(v, ink, "50%")}</div>'
ed = hero('Retour en images', 'Édition', ' 2025',
          '<p>Samedi 10 mai 2025, de 10 h à 23 h<br>Paris 13e</p>',
          'yiibidiyizibiiydiibiyozi', '10.05') + f'''
<section class="wrap sec">
{sec_title('La ', 'galerie', '<a class="btn-y-i" href="#album">Voir l\'album complet</a>')}
<div class="gallery">{gal}</div>
<p class="credit">Photos de la journée du 10 mai 2025 : Aeromedia.</p>
</section>
<section id="album" class="band-in">
<div class="wrap sec">
{sec_title('L\'album ', 'complet', f'<p>{len(ALB)} photos de la journée. Touchez une photo pour l\'agrandir.</p>', color='y')}
<div class="album">{''.join(p25(n, f"Photo {i + 1} de l'édition 2025 du festival Bam'Art", lb='album') for i, n in enumerate(ALB))}</div>
</div>
</section>
<section class="split">
<div class="split-y">
<p class="kicker">Vous y étiez ?</p>
<h2 class="h-md">Retrouvez-vous dans l'album</h2>
<p>Pour recevoir une photo en grand format ou demander son retrait, écrivez à l'association : {MAIL}</p>
<a class="btn-i" {WA}>Écrire sur WhatsApp</a>
</div>
<div class="split-p">
<p class="kicker">Et en 2027</p>
<h2 class="h-md" style="color:{IN}">Rendez-vous en {DL}</h2>
<p>Les packs de la prochaine édition sont sur la page billets.</p>
<a class="link-i" href="billets.html">Choisir mon pack</a>
</div>
</section>'''
page('edition-2025.html', "Bam'Art 2027 · Édition 2025",
     "Maquette de la page Édition 2025 du festival Bam'Art : galerie de photos de la journée du 10 mai 2025 à Paris 13e et l'album complet de la journée.",
     'edition-2025.html', ed)

shutil.copy('/home/user/bamart/site/style.css', os.path.join(OUT, 'css', 'style.css'))
shutil.copytree(P25 + 'full', os.path.join(OUT, 'images', '2025', 'full'), dirs_exist_ok=True)
shutil.copytree(P25 + 'thumb', os.path.join(OUT, 'images', '2025', 'thumb'), dirs_exist_ok=True)
IMG = '/home/user/bamart/img/'
for pre, folder in [('intervenant-', 'intervenants'), ('logo-', 'logos'), ('exposant-', 'exposants'), ('culture-', 'culture'), ('conference-', 'conferences'), ('association-', 'association')]:
    os.makedirs(os.path.join(OUT, 'images', folder), exist_ok=True)
    for f in os.listdir(IMG):
        if f.startswith(pre) and f not in ('logo-iyu.jpg', 'logo-trace-africa.jpg', 'logo-africa-radio.jpg'):
            shutil.copy(IMG + f, os.path.join(OUT, 'images', folder, f[len(pre):]))
print('ok')
