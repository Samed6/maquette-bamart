# Site du festival Bam'Art 2027

Site du festival Bam'Art (association Bami Power Solidaire, Paris), écrit en HTML, CSS et JavaScript, sans framework et sans étape de compilation. Chaque page est un fichier HTML à part ; le style et les scripts sont partagés par toutes les pages.

Le site prend la suite de la maquette validée par l'association, avec ses retours : page Programme, donateurs sous les sponsors, emplacement de l'affiche et diaporama en haut de l'accueil.

## Pages

| Fichier | Page |
| --- | --- |
| `index.html` | Accueil (diaporama, programme résumé, affiche, conférences, packs) |
| `billets.html` | Billets et packs |
| `programme.html` | Programme heure par heure, cuisine, affiche |
| `tombola.html` | Tombola et jeux : lots, participation, jeux, règlement |
| `conferences.html` | Les 4 conférences |
| `a-propos.html` | L'association |
| `sponsors.html` | Sponsors, donateurs et dons (`#donateurs`) |
| `exposants.html` | Stands exposants |
| `edition-2025.html` | Retour sur l'édition 2025 |
| `politique-de-confidentialite.html` | Politique de confidentialité |
| `404.html` | Page affichée quand une adresse n'existe pas |

## Structure

```
css/style.css     feuille de style commune
js/config.js      réglages du site (date, lieu, contacts, affiche, liens de paiement)
js/main.js        menu mobile, pause du diaporama, visionneuse photo, apparitions, lecture de config.js
images/           photos et logos, rangés par dossier (images/2025 : photos de l'édition 2025)
favicon.svg       icône de l'onglet
.htaccess         réglages Apache pour LWS : HTTPS, page 404, compression, cache
robots.txt        consignes pour les moteurs de recherche
sitemap.xml       liste des pages pour Google
```

## Mettre à jour le contenu : js/config.js

Tout ce qui va changer avant le festival se règle dans `js/config.js`, sans toucher aux pages :

- `evenement` : date courte, date longue, lieu, horaires.
- `contact` : téléphone, numéro WhatsApp (indicatif et numéro, sans espace ni +), e-mail.
- `affiche` : chemin de l'affiche, par exemple `images/affiche-2027.jpg`. Elle s'affiche alors sur l'accueil et le programme, avec son bouton de téléchargement.
- `paiement` : un lien PayPal ou Stripe par pack (`standard`, `confort`, `medium`, `premium`, `entree`, `entree-conferences`, `tombola`, `stand-start`, `stand-medium`, `stand-premium`, `don`).

Tant qu'un lien vaut `""`, le bouton correspondant affiche « Bientôt disponible » et ne mène nulle part. Dès qu'il est rempli, le bouton ouvre la page de paiement dans un nouvel onglet.

Le texte présent dans le HTML sert de valeur de secours si JavaScript est désactivé : après un changement de contact, de date ou de lieu, le reporter aussi dans les pages (rechercher l'ancien texte dans tous les fichiers `.html`).

## Photos de l'édition 2025

Les 98 photos retenues (sur 146 reçues, doublons écartés) existent en deux tailles : `images/2025/thumb/` (560 px, pour les vignettes) et `images/2025/full/` (1 280 px, pour la visionneuse et les grands formats). Elles alimentent le diaporama de l'accueil, la galerie et l'album de la page Édition 2025, et les bandeaux photo des pages Programme, Conférences, Exposants et À propos. Un clic sur une photo l'ouvre en grand ; les flèches du clavier passent à la suivante.

## Tester en local

Ouvrir `index.html` dans le navigateur suffit. Pour tester comme en ligne :

```
python3 -m http.server 8000
```

puis ouvrir http://localhost:8000.

## Modifier une page

Les pages se modifient directement dans leur fichier HTML. L'en-tête et le pied de page sont recopiés dans chaque page : un changement du menu ou du pied de page se fait dans tous les fichiers `.html` (y compris `404.html`).

Après une modification de `css/style.css` ou des fichiers `js/`, changer le numéro `?v=15` dans les balises `<link>` et `<script>` de toutes les pages pour forcer les navigateurs à recharger.

Les adresses complètes en `https://festibamart.com/` (balises `canonical`, `og:` et `sitemap.xml`) sont à changer si le site passe sur un autre domaine.

## Ce qui reste à fournir par l'association

En attendant, le site affiche « annoncé prochainement » ou « Bientôt disponible » aux endroits concernés.


- Date, lieu et horaires de l'édition 2027 (juillet).
- E-mail de contact et numéro WhatsApp définitifs.
- Liens de paiement PayPal ou Stripe des packs, des stands et des dons, et les formules définitives.
- Billets avec QR code : l'outil reste à choisir.
- L'affiche 2027.
- Une vidéo de l'édition 2025, si l'association veut en montrer une.
- Le logo Bam'Art en bonne qualité.
- Les intervenants 2027, les horaires définitifs, les noms des donateurs, les contreparties des sponsors.
- Les dimensions du stand Premium et le compte Instagram du festival.
- Les lots 2027, la liste des jeux et le règlement de la tombola.
- La relecture de la politique de confidentialité : adresse du siège, numéro RNA, durée de conservation et nom du prestataire de paiement.

## Mise en ligne sur LWS

Le site est en ligne sur https://festibamart.com, hébergé chez LWS. Sur l'hébergement, le dossier du site est `htdocs/festibamart.com`.

Pour une mise à jour, envoyer les fichiers modifiés dans ce dossier, par le gestionnaire de fichiers du panel LWS ou par FTP. Le fichier `.htaccess` fait partie du site : il force le HTTPS, retire le www et branche la page 404. Ne pas envoyer le dossier `.git` ni le README.

L'ancien site WordPress de l'édition 2025 est gardé tel quel dans `htdocs/ancien-site-wordpress-2025`, hors ligne. Sa base de données n'a pas été touchée.
