/*
  Réglages du site Bam'Art.
  C'est le seul fichier à modifier pour mettre à jour la date, les contacts,
  l'affiche et les liens de paiement. Laisser "" tant qu'une valeur n'est pas connue :
  le bouton concerné affiche alors « Bientôt disponible » et ne mène nulle part.
*/
window.BAMART = {
  evenement: {
    dateCourte: "Juillet",            // grand chiffre en haut des pages, par exemple "11.07"
    dateLongue: "Juillet 2026",       // par exemple "Samedi 11 juillet 2026"
    lieu: "Lieu à confirmer",
    horaires: "Horaires à confirmer"  // par exemple "De 10 h à 23 h"
  },

  contact: {
    telephone: "+33 6 34 09 39 80",          // affiché tel quel
    whatsapp: "33634093980",                 // indicatif + numéro, sans espace ni +
    email: "roberto.ngangoum@yahoo.fr"
  },

  // Chemin de l'affiche, par exemple "images/affiche-2026.jpg"
  affiche: "",

  // Lien du dossier photos de l'édition 2025 (Google Drive ou autre)
  albumPhotos: "",

  // Liens de paiement PayPal ou Stripe, un par pack
  paiement: {
    "standard": "",
    "confort": "",
    "medium": "",
    "premium": "",
    "entree": "",
    "entree-conferences": "",
    "tombola": "",
    "stand-start": "",
    "stand-medium": "",
    "stand-premium": "",
    "don": ""
  },

  // Les notes de travail (textes « à confirmer ») restent visibles tant que c'est true.
  // Passer à false avant la mise en ligne.
  notesDeTravail: true
};
