[English](../privacy_policy) | [Deutsch](../de/privacy_policy) | [Español](../es/privacy_policy) | **Français** | [中文](../zh/privacy_policy) | [한국어](../ko/privacy_policy) | [日本語](../ja/privacy_policy)

# Politique de confidentialité d’Anonymize Faces

**Date d’entrée en vigueur : 19 août 2026**

## Introduction

Bienvenue sur la page de la politique de confidentialité d’Anonymize Faces. Nous respectons votre vie privée et nous engageons à la protéger. La présente Politique de confidentialité explique comment nous traitons vos informations lorsque vous utilisez notre application.

## En résumé

**Anonymize Faces ne collecte, ne stocke ni ne transmet aucune donnée personnelle.** Toute la détection des visages et des personnes ainsi que toute l’anonymisation se font localement sur votre appareil. Vos photos et vidéos, originales ou anonymisées, ne sont jamais envoyées en ligne par cette app.

## Les informations que nous ne collectons pas

La confidentialité est la raison d’être de notre app. Nous ne collectons aucune des données suivantes :

- Identifiants personnels (nom, adresse e-mail, numéro de téléphone, etc.)
- Photos ou vidéos que vous traitez : elles ne quittent jamais votre appareil par le biais de cette app
- Données de localisation
- Informations sur l’appareil
- Statistiques d’utilisation ou rapports de plantage
- Historique de navigation
- Cookies ou données de suivi
- Toute autre information personnelle

## Fonctionnement de l’app

- Vous choisissez des photos ou une vidéo avec le sélecteur standard du système d’Apple. L’app ne voit que ce que vous sélectionnez explicitement ; sa simple installation ne lui donne jamais accès à l’ensemble de votre photothèque.
- La détection des visages et des personnes (avec Vision, la technologie d’Apple exécutée sur l’appareil) et l’anonymisation (traitement d’image sur l’appareil, y compris l’IA sur l’appareil pour la fonctionnalité facultative « Visage réaliste ») s’exécutent localement, entièrement sur votre appareil.
- Les résultats anonymisés sont enregistrés dans un album séparé de votre photothèque, « Anonymized ». Vos photos et vidéos originales ne sont jamais modifiées.
- Rien de tout cela (ni vos originaux, ni vos résultats anonymisés, ni aucune étape intermédiaire) n’est jamais transmis, ni à nous ni à un tiers.

## Données faciales

Anonymize Faces existe précisément pour détecter et masquer des visages. Cette section explique donc
ce processus en détail, séparément du résumé général ci-dessus.

**Quelles données faciales sont créées.** Lorsque vous choisissez une photo ou une vidéo, Vision, la
technologie d’Apple exécutée sur l’appareil, l’analyse pour localiser les visages
(`VNDetectFaceRectanglesRequest` et, selon le style de masquage choisi,
`VNDetectFaceLandmarksRequest`). Cette analyse ne produit que des données géométriques : les coordonnées
en pixels d’un cadre autour de chaque visage et, pour quelques styles de masquage, un petit nombre de
points de repère du visage (comme la position des yeux ou le contour du visage), utilisés uniquement pour
donner la bonne forme au masquage. L’app ne crée ni représentation vectorielle du visage, ni gabarit biométrique, ni aucune autre
représentation destinée à identifier ou à réidentifier une personne, et ces données ne permettent pas de
déterminer à qui appartient un visage.

**Comment elles sont utilisées.** Ces données géométriques servent uniquement à indiquer à l’app où
appliquer un flou, une pixelisation, un bloc opaque ou un remplacement généré par IA sur chaque visage
détecté. Elles ne sont jamais utilisées à des fins de reconnaissance faciale, de vérification d’identité,
d’authentification, de publicité ou de profilage, ni à aucune autre fin que la production de la photo ou
de la vidéo anonymisée que vous avez demandée.

**Stockage et conservation.** Ces données faciales n’existent qu’en mémoire pendant le traitement d’une
photo ou d’une vidéo, et sont effacées dès que le traitement de cet élément est terminé ; au plus tard, à la
fermeture de l’app. Elles ne sont jamais écrites sur le disque en tant que telles. Les seuls éléments
enregistrés sur le disque sont : (1) le résultat anonymisé que vous choisissez d’enregistrer, qui, par
conception, ne contient plus les pixels d’origine permettant d’identifier le visage dans les zones détectées
et masquées, et (2) pour les abonnés Pro qui utilisent la fonctionnalité facultative Historique de l’app, une
miniature de ce même résultat déjà anonymisé (jamais du visage d’origine), stockée localement
sur l’appareil et que vous pouvez supprimer à tout moment depuis l’app.

**Partage.** Les données faciales ne sont jamais partagées avec un tiers et ne sont jamais transmises où que
ce soit, y compris à nous. La détection et le traitement se font entièrement sur l’appareil ; l’app n’effectue
aucun appel réseau susceptible d’envoyer hors de l’appareil des photos, des vidéos, des zones de visage
détectées ou toute donnée qui en serait dérivée.

**Lieu de stockage.** Nulle part en dehors de l’appareil. Toutes les données faciales résident uniquement dans
la mémoire de votre appareil pendant le traitement, sur du matériel que vous contrôlez, le temps nécessaire
pour produire votre résultat anonymisé.

**Suppression.** Comme les données faciales ne sont jamais conservées au-delà de l’opération qui les a créées,
vous n’avez pas à en demander la suppression : elles cessent d’exister d’elles-mêmes une fois le
traitement de la photo ou de la vidéo terminé. Vous pouvez supprimer à tout moment les résultats anonymisés enregistrés dans votre
photothèque et les miniatures de l’Historique (ni les uns ni les autres ne contiennent les données faciales d’origine
détectées, seulement le résultat déjà masqué), depuis l’app Photos ou l’écran Historique de l’app.

## Métadonnées des photos et vidéos

Par défaut, Anonymize Faces supprime la position, l’horodatage et les métadonnées de l’appareil des copies anonymisées avant de les enregistrer. Les abonnés Pro peuvent choisir d’inscrire une position et/ou une date personnalisées dans un fichier anonymisé au lieu de supprimer ces données ; il s’agit d’une valeur que vous choisissez vous-même et que l’app inscrit localement sur votre appareil. Elle n’est jamais envoyée, ni à nous ni à qui que ce soit d’autre.

## Accès à la photothèque

L’app demande l’autorisation d’enregistrer les résultats anonymisés dans un nouvel album de Photos. Cette autorisation sert uniquement à l’enregistrement. Le choix des photos ou de la vidéo à anonymiser passe par le sélecteur du système d’Apple, qui ne nécessite aucune autorisation portant sur l’ensemble de la photothèque.

## Historique dans l’app (Pro)

Les abonnés Pro peuvent, s’ils le souhaitent, conserver un journal local de leurs anonymisations passées (une miniature et quelques informations de base, pas des copies complètes de vos photos) afin de les consulter plus tard dans l’app. Cet historique est stocké uniquement sur votre appareil, n’est jamais transmis et peut être effacé à tout moment depuis l’app.

## Abonnements et paiement

Anonymize Faces Pro est un abonnement à renouvellement automatique, facturé et géré entièrement par Apple via l’App Store et votre compte Apple. Nous ne recevons, ne traitons et ne stockons aucune information de paiement ; cette transaction est régie par les pratiques de confidentialité d’Apple. Consultez l’[Engagement de confidentialité d’Apple](https://www.apple.com/legal/privacy/fr-ww/) pour savoir comment Apple traite les achats sur l’App Store.

## Services tiers

Notre app n’intègre aucun service tiers d’analyse, de publicité ou de suivi. Nous n’utilisons pas d’outil de rapport de plantage, car cela signifierait que des données concernant votre appareil le quittent, ce qui va à l’encontre de l’objectif même de cette app.

## Sécurité des données

Comme nous ne collectons ni ne recevons aucune de vos données, il n’existe aucun risque qu’elles soient compromises sur un serveur qui nous appartiendrait. Tout ce que l’app traite ou stocke est protégé par les fonctions de sécurité intégrées à votre appareil.

## Protection des enfants

Notre application ne collecte aucune information personnelle auprès des enfants de moins de 13 ans, car elle n’en collecte auprès de personne.

## Modifications de la présente Politique de confidentialité

Nous pouvons mettre à jour notre Politique de confidentialité de temps à autre. Nous vous informerons de tout changement en publiant la nouvelle Politique de confidentialité sur cette page et en actualisant la « Date d’entrée en vigueur » indiquée en haut.

## Vos droits

Comme nous ne collectons aucune donnée personnelle, nous ne détenons aucune information personnelle vous concernant à laquelle vous pourriez accéder ou que vous pourriez corriger, mettre à jour ou supprimer. Tout ce que l’app traite ou stocke reste sur votre appareil et sous votre contrôle à tout moment.

## Nous contacter

Pour toute question concernant la présente Politique de confidentialité, écrivez-nous (en indiquant « (Privacy) » dans l’objet) :

- E-mail : garazraz@outlook.com

## Exigences de l’App Store

La présente Politique de confidentialité est fournie pour répondre aux exigences de l’App Store d’Apple. Même si nous ne collectons aucune donnée, Apple exige que toutes les apps disposent d’une politique de confidentialité.

[← Retour à l’assistance](index.html) | [Conditions d’utilisation](terms_of_service)
