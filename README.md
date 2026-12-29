# Site du festival Bam'Art 2027

Site statique en HTML, CSS et JavaScript du festival Bam'Art (Bami Power Solidaire, Paris). Il reprend le design de la maquette validée par l'association, avec ses retours : page Programme, donateurs sous les sponsors, emplacement de l'affiche et diaporama en haut de l'accueil.

Aucun outil à installer : pas de framework, pas de build obligatoire.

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

## Structure

```
css/style.css     feuille de style commune
js/config.js      réglages du site (date, contacts, affiche, liens de paiement)
js/main.js        menu mobile, pause du diaporama, visionneuse photo, apparitions, lecture de config.js
images/           photos et logos, rangés par dossier (images/2025 : photos de l'édition 2025)
.source/build.py  générateur Python des pages (facultatif, voir plus bas)
```

## Mettre à jour le contenu : js/config.js

Tout ce qui va changer avant le festival se règle dans `js/config.js`, sans toucher aux pages :

- `evenement` : date courte, date longue, lieu, horaires.
- `contact` : téléphone, numéro WhatsApp (indicatif et numéro, sans espace ni +), e-mail.
- `affiche` : chemin de l'affiche, par exemple `images/affiche-2027.jpg`. Elle s'affiche alors sur l'accueil et le programme, avec son bouton de téléchargement.
- `paiement` : un lien PayPal ou Stripe par pack (`standard`, `confort`, `medium`, `premium`, `entree`, `entree-conferences`, `tombola`, `stand-start`, `stand-medium`, `stand-premium`, `don`).
- `notesDeTravail` : `true` affiche les petites notes « à confirmer », `false` les retire. À passer à `false` avant la mise en ligne.

Tant qu'un lien vaut `""`, le bouton correspondant affiche « Bientôt disponible » et ne mène nulle part. Dès qu'il est rempli, le bouton ouvre la page de paiement dans un nouvel onglet.

Le texte présent dans le HTML sert de valeur de secours si JavaScript est désactivé : après un changement de contact ou de date, le plus propre est de le reporter aussi dans `.source/build.py` et de régénérer les pages.

## Photos de l'édition 2025

Les 98 photos retenues (sur 146 reçues, doublons écartés) existent en deux tailles : `images/2025/thumb/` (560 px, pour les vignettes) et `images/2025/full/` (1 280 px, pour la visionneuse et les grands formats). Elles alimentent le diaporama de l'accueil, la galerie et l'album de la page Édition 2025, et les bandeaux photo des pages Programme, Conférences, Exposants et À propos. Un clic sur une photo l'ouvre en grand ; les flèches du clavier passent à la suivante.

## Tester en local

Ouvrir `index.html` dans le navigateur suffit. Pour tester comme en ligne :

```
python3 -m http.server 8000
```

puis ouvrir http://localhost:8000.

## Régénérer les pages (facultatif)

Les 9 pages partagent le même en-tête et le même pied de page. Elles sont produites par `.source/build.py`, ce qui évite de recopier une modification du menu dans chaque fichier. Le script attend Python 3 avec Pillow et des chemins de travail propres à sa machine d'origine : on peut aussi modifier directement les fichiers HTML.

Après une modification de `css/style.css` ou des fichiers `js/`, changer le numéro `?v=14` dans les balises `<link>` et `<script>` des pages pour forcer le navigateur à recharger.

## Ce qui reste à fournir par l'association

- Date, lieu et horaires de l'édition 2027 (juillet).
- E-mail de contact et numéro WhatsApp définitifs.
- Liens de paiement PayPal ou Stripe des packs, des stands et des dons, et les formules définitives.
- Billets avec QR code : l'outil reste à choisir.
- L'affiche 2027.
- Une vidéo de l'édition 2025, si l'association veut en montrer une.
- Le logo Bam'Art en bonne qualité.
- Les intervenants 2027, les noms des donateurs, les formules de sponsoring.
- Les lots 2027, la liste des jeux et le règlement de la tombola.
- Les mentions de la politique de confidentialité (adresse du siège, RNA, durée de conservation, prestataires).

## Mise en ligne

Le site est servi par GitHub Pages depuis la branche `main` : https://samed6.github.io/maquette-bamart/
