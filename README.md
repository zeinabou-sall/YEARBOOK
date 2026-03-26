EARBOOK - Générateur de Yearbook en Python

 Description
Ce projet consiste à développer une application en Python permettant de générer automatiquement un **yearbook (livret de promotion)** à partir de données étudiantes.

Le programme crée un document structuré comprenant :
- Une page de garde avec le logo et le nom de la promotion
- Une page avec la photo de classe
- Une ou plusieurs pages contenant les étudiants avec leurs informations

Le rendu final est généré au format **PDF (A4)**.

 Objectifs du projet
- Manipuler des images avec la bibliothèque **Pillow**
- Générer automatiquement un document structuré
- Implémenter des algorithmes de traitement d’image
- Respecter une architecture propre et modulaire en Python



 Fonctionnalités
 Structure du yearbook
- Page de garde personnalisée
- Page avec photo de classe
- Pages avec étudiants (photos + informations)

 Traitement d’images
- Redimensionnement des images (algorithme implémenté)
- Conversion en noir et blanc ou couleur
- Floutage de certaines images (box blur)
- Ajout de badges (délégué / suppléant)

 Affichage des données
- Nom et prénom des étudiants
- Citations (optionnel)
- Mise en page dynamique selon le nombre d’étudiants

Options disponibles
- Format : portrait ou paysage
- Affichage :
  - uniquement nom/prénom
  - nom + citation
