// ======================================================================
//  RÉGLAGES DE LA BOUTIQUE
//  Changez les prix ici : tout le site suit, dans les trois langues.
//  Prix en dollars canadiens, avec un point (19.99).
// ======================================================================
window.BOUTIQUE = {
  nom: 'Alain Boily',      // le nom affiché en haut et en bas du site
  courriel: '',            // votre courriel pour les clients (vide = non affiché)
  gardo: {
    prix: 19.99            // le lien d'achat de Gardo reste dans app/config.js (achatUrl)
  },
  sloop: {
    prix: 4.99,            // 0 = gratuit, avec le bouton de téléchargement
    achatUrl: ''           // le lien de paiement Lemon Squeezy de Sloop
  }
};
// « 19,99 $ CA » en français et en espagnol, « CA$19.99 » en anglais
window.prixBoutique = function (v, langue) {
  var n = Number(v).toFixed(2);
  return langue === 'en' ? 'CA$' + n : n.replace('.', ',') + ' $ CA';
};
