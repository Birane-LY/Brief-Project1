# Brief-Project1
Premier Brief Project de la formation dans lequel on est amené à reproduire l'USSD d'Orange Money.

Contexte du Projet
Ce projet est une simulation simplifiée d'un service financier mobile via le protocole USSD. L'application, exécutée en ligne de commande, permet de reproduire l'expérience utilisateur d'Orange Money : navigation par menus, gestion de solde, transactions sécurisées et historique.

L'accent a été mis sur la logique métier (frais de transfert, annulation) et la persistance des données (sauvegarde automatique en JSON).

 Fonctionnalités
Le programme propose un portail interactif accessible via le code simulateur #144# :

Achat de Forfait : Sélection de pass (Internet) avec mise à jour du solde.

Transfert d'Argent : Envoi de fonds vers un numéro tiers avec calcul automatique des frais (1%).

Annulation de Transfert : Possibilité d'annuler la dernière transaction de transfert uniquement (Logique LIFO).

Historique des Transactions : Consultation de l'ensemble des activités réalisées, du plus récent au plus ancien.

Persistance JSON : Sauvegarde en temps réel. Si vous fermez et relancez le programme, votre solde et votre historique sont conservés.

 Règles de Gestion & Logique Machine
Pour garantir un fonctionnement réaliste, le système intègre plusieurs barrières logiques :

Sécurité : Chaque opération sensible nécessite la validation d'un code secret à 4 chiffres.

Gestion des Erreurs : Le programme gère les saisies incorrectes (lettres à la place de chiffres) et les soldes insuffisants sans s'arrêter.

Résilience du Stockage :

Si le fichier orange_money_data.json est absent, le système s'initialise avec un solde par défaut.

Si le fichier est corrompu, une gestion d'exception (try/except) réinitialise proprement les données.
 Structure du Projet


.
├── main.py                # Code source principal
├── orange_money_data.json # Fichier de stockage des données (généré automatiquement)
└── README.md              # Documentation du projet

Lancement :

Code d'accès : Tapez #144# au démarrage pour accéder au menu.

 Structure des Données (JSON)
Les données sont stockées sous cette forme pour permettre une lecture facile par la machine :

JSON

{
    "id": ["77XXXXXXX", "1234"],
    "solde_om": 50000,
    "historique": [
        "Transfert : 5000F vers 771234567 (Frais: 50F)",
        "Achat Pass : 1Go pour 500F"
    ],
    "recuperation_transfert": [5050]
}
 Auteur
Birane LY - Développement et Logique métier

Projet réalisé dans le cadre du Brief Project 1 - Python.
