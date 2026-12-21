// ======================================================================
//  RÉGLAGES DE LA BOUTIQUE
//  Changez les prix ici : tout le site suit, dans les trois langues.
//  Prix en dollars canadiens, avec un point (19.99).
// ======================================================================
window.BOUTIQUE = {
  nom: 'Nordily',          // le nom affiché en bas du site
  courriel: 'nordily.logiciels@gmail.com',            // votre courriel pour les clients (vide = non affiché)
  gardo: {
    prix: 19.99            // le lien d'achat de Gardo reste dans app/config.js (achatUrl)
  },
  ensemble: {
    prix: 24.98            // prix des deux ensemble (moins cher = rabais affiché dans le panier)
  },
  sloop: {
    prix: 4.99,            // 0 = gratuit, avec le bouton de téléchargement
    achatUrl: ''           // (ancien réglage, laissez vide)
  },
  // Liens de paiement Polar (Products → Checkout Links → copier le lien)
  // Produits Polar : Gardo a2cfc7c2-cb5d-4e02-9104-31b739f09f56, Sloop 2d4b70c1-45ce-4b48-8426-685abe07a052,
  // Ensemble f4727a59-bb59-4b82-a9ca-3473135f0ce7
  polar: {
    gardo: '',             // ex. : 'https://buy.polar.sh/polar_cl_...'
    sloop: '',
    ensemble: ''           // produit « Ensemble Gardo + Sloop »
  }
};
// « 19,99 $ CA » en français et en espagnol, « CA$19.99 » en anglais
window.prixBoutique = function (v, langue) {
  var n = Number(v).toFixed(2);
  return langue === 'en' ? 'CA$' + n : n.replace('.', ',') + ' $ CA';
};
