import json
import os

# --- CONFIGURATION DE LA PERSISTANCE ---
FICHIER_DONNEES = "orange_money_data.json"

def charger_donnees():
    """Charge les données depuis le fichier JSON ou initialise les données par défaut."""
    if os.path.exists(FICHIER_DONNEES):
        try:
            with open(FICHIER_DONNEES, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            print("Erreur lors de la lecture des données. Réinitialisation...")
    
    return {
        "id": ["776543210", "5678"],
        "solde_om": 100000,
        "solde_credit": 0,
        "solde_data": 0,
        "recuperation_transfert": [],
        "historique": []
    }

def sauvegarder_donnees(comptes):
    """Sauvegarde les données actuelles dans le fichier JSON."""
    try:
        with open(FICHIER_DONNEES, "w", encoding="utf-8") as f:
            json.dump(comptes, f, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"Erreur lors de la sauvegarde : {e}")

# --- FONCTIONS UTILITAIRES ---

def verifier_code(comptes):
    """Vérification du code PIN avec gestion des tentatives."""
    tentatives = 3
    while tentatives > 0:
        code_pin = input("Entrez votre code secret : ").strip()
        if code_pin == comptes["id"][1]:
            return True
        else:
            tentatives -= 1
            print(f"Code secret invalide. Tentatives restantes : {tentatives}")
    return False

def ajouter_historique(comptes, message):
    """Ajoute une entrée à l'historique et sauvegarde."""
    comptes["historique"].append(message)
    sauvegarder_donnees(comptes)

# --- ACTIONS DU PORTAIL ---

def achat_credit(comptes):
    print("\n--- Achat de crédit via OM ---")
    montant = input("Montant du crédit à acheter : ").strip()
    
    if montant.isdigit() and int(montant) >= 100:
        montant = int(montant)
        if comptes["solde_om"] >= montant:
            if verifier_code(comptes):
                comptes["solde_om"] -= montant
                comptes["solde_credit"] += montant
                ajouter_historique(comptes, f"Achat crédit : {montant}F")
                print(f"Crédit acheté ! Nouveau solde OM: {comptes['solde_om']} FCFA")
            else:
                print("Opération annulée.")
        else:
            print("Solde OM insuffisant.")
    else:
        print("Montant invalide (minimum 100 FCFA).")

#Logiquement, on ne peut pas acheter de pass si au préalable, on n'a pas de crédit,
#  mais c'est possible sur Orange Money, donc fonction inutile
# def verifier_credit(comptes):
#     while True:
#         if comptes["solde_credit"] < 200:
#             print(f"Impossible d'acheter un pass, solde insuffisant: {comptes["solde_credit"]} FCFA")

#         else:
#             return True
#         break
def achat_pass(comptes):    
    while True:
        print("\n--- Achat de Pass Internet ---")
        print("1. Pass Jour (100Mo/200F)")
        print("2. Pass 24h (1Go/500F)")
        print("3. Pass Semaine (2Go/2000F)")
        print("0. Retour")
        
        choix = input("Votre choix : ").strip()
        
        # Utilisation du MATCH CASE pour la sélection des pass
        match choix:
            case "1":
                tarif, volume = 200, 100
            case "2":
                tarif, volume = 500, 1000
            case "3":
                tarif, volume = 2000, 2048
            case "0":
                break
            case _:
                print("Choix invalide.")
                continue
        
        if comptes["solde_om"] >= tarif:
            if verifier_code(comptes):
                comptes["solde_om"] -= tarif
                comptes["solde_data"] += volume
                ajouter_historique(comptes, f"Achat Pass : {volume}Mo pour {tarif}F")
                print(f"Pass activé ! Nouveau solde Data : {comptes['solde_data']} Mo")
                break
            else:
                print("Opération annulée.")
                break
        else:
            print("Solde insuffisant.")
            break

def gerer_transfert(comptes):
    while True:
        print("\n--- TRANSFERT D'ARGENT ---")
        print("1. Transfert national")
        print("2. Annuler dernier transfert")
        print("0. Retour")
        
        choix = input("Votre choix : ").strip()
        
        # Utilisation du MATCH CASE pour le menu transfert
        match choix:
            case "1":
                dest = input("Numéro du destinataire : ").strip()
                if (dest.startswith("77") or dest.startswith("78")) and len(dest) == 9 and dest.isdigit():
                    montant = input("Montant à envoyer : ").strip()
                    if montant.isdigit() and int(montant) >= 100:
                        montant = int(montant)
                        frais = int(montant * 0.01)
                        total = montant + frais
                        if comptes["solde_om"] >= total:
                            if verifier_code(comptes):
                                comptes["solde_om"] -= total
                                comptes["recuperation_transfert"].append(total)
                                ajouter_historique(comptes, f"Transfert : {montant}F vers {dest}")
                                print(f"{montant}F envoyé au {dest}. Frais : {frais}F.")
                                break
                            else:
                                print("Opération annulée.")
                        else:
                            print("Solde insuffisant.")
                    else:
                        print("Montant invalide.")
                else:
                    print("Numéro invalide.")
            
            case "2":
                if len(comptes["recuperation_transfert"]) > 0:
                    if verifier_code(comptes):
                        dernier_montant = comptes["recuperation_transfert"].pop()
                        comptes["solde_om"] += dernier_montant
                        ajouter_historique(comptes, f"Annulation transfert : +{dernier_montant}F")
                        print(f"Annulation réussie ! {dernier_montant}F remis sur votre compte.")
                        break
                    else:
                        print("Opération annulée.")
                else:
                    print("Aucune transaction à annuler.")
            
            case "0":
                break
            
            case _:
                print("Option invalide.")

def afficher_historique(comptes):
    print("\n--- Historique de vos transactions ---")
    if not comptes["historique"]:
        print("Aucune transaction enregistrée.")
    else:
        for trax in reversed(comptes["historique"]):
            print(f"• {trax}")
    input("\nAppuyez sur Entrée pour continuer...")

def compte_orange(comptes):
    if verifier_code(comptes):
        print("\n--- MON COMPTE ---")
        print(f"Numéro : {comptes['id'][0]}")
        print(f"Solde OM : {comptes['solde_om']} FCFA")
        print(f"Solde Crédit : {comptes['solde_credit']} FCFA")
        print(f"Solde Data : {comptes['solde_data']} Mo")
        input("\nAppuyez sur Entrée pour continuer...")

# --- STRUCTURE DU PORTAIL ---

portail_orange = {
    "titre": "ORANGE MONEY SÉNÉGAL",
    "options": {
        "1": {"titre": "Achat de crédit", "action": achat_credit},
        "2": {"titre": "Achat de Pass", "action": achat_pass},
        "3": {"titre": "Transfert", "action": gerer_transfert},
        "4": {"titre": "Historique", "action": afficher_historique},
        "5": {"titre": "Mon compte", "action": compte_orange},
        "6": {"titre": "Quitter"}
    }
}

# --- NAVIGATEUR ---

def naviguer(menu, comptes):
    while True:
        print(f"\n=== {menu['titre']} ===")
        for k, v in menu["options"].items():
            print(f"{k}. {v['titre']}")
        
        choix = input("\nChoix : ").strip()
        
        # Utilisation du MATCH CASE pour la navigation principale
        match choix:
            case "6":
                print("Merci d'avoir utilisé Orange Money.")
                break
            case key if key in menu["options"]:
                option = menu["options"][key]
                if "action" in option:
                    option["action"](comptes)
                else:
                    print("Service en maintenance.")
            case _:
                print("Option invalide.")

def lancer_ussd():
    print("=== Portail USSD Orange Money ===")
    comptes = charger_donnees()
    while True:
        saisie = input("\nVeuillez entrer le code (ex: #144#) : ").strip()
        match saisie:
            case "#144#":
                naviguer(portail_orange, comptes)
                break
            case _:
                print("Code IHM non valide.")

if __name__ == "__main__":
    lancer_ussd()