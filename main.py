taches = []


def afficher_menu():
    print("\n--- Menu ---")
    print("1 - Ajouter une tache")
    print("2 - Afficher les taches")
    print("3 - Rechercher une tache")
    print("4 - Modifier une tache")
    print("5 - Supprimer une tache")
    print("0 - Quitter")


def ajouter():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    # on évite d'ajouter deux fois la même tâche
    if titre.lower() in [t.lower() for t in taches]:
        print("Cette tâche existe déjà.")
        return
    taches.append(titre)
    print("Tâche ajoutée.")


def afficher():
    if len(taches) == 0:
        print("La liste est vide.")
        return
    for i, t in enumerate(taches, start=1):
        print(f"{i}. {t}")
    print(f"Total : {len(taches)} tâche(s)")


def rechercher():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i, t in enumerate(taches, start=1):
        # on compare en minuscules pour ignorer la casse
        if mot in t.lower():
            print(f"{i}. {t}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")


def choisir_numero():
    """Demande un numéro de tâche. Retourne l'indice (0, 1, ...) ou None si invalide."""
    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Erreur : veuillez saisir un nombre.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Erreur : ce numéro de tâche n'existe pas.")
        return None
    return numero - 1


def modifier():
    if len(taches) == 0:
        print("La liste est vide, rien à modifier.")
        return
    afficher()
    indice = choisir_numero()
    if indice is None:
        return
    nouveau = input("Nouveau titre : ").strip()
    if nouveau == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    # doublon avec une AUTRE tâche (on peut garder le même titre pour la tâche elle-même)
    autres = [t.lower() for i, t in enumerate(taches) if i != indice]
    if nouveau.lower() in autres:
        print("Cette tâche existe déjà.")
        return
    taches[indice] = nouveau
    print("Tâche modifiée.")


def supprimer():
    if len(taches) == 0:
        print("La liste est vide, rien à supprimer.")
        return
    afficher()
    indice = choisir_numero()
    if indice is None:
        return
    confirmation = input(f"Supprimer « {taches[indice]} » ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(indice)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


while True:
    afficher_menu()
    choix = input("Votre choix : ").strip()
    if choix == "1":
        ajouter()
    elif choix == "2":
        afficher()
    elif choix == "3":
        rechercher()
    elif choix == "4":
        modifier()
    elif choix == "5":
        supprimer()
    elif choix == "0":
        print("Au revoir !")
        break
    else:
        print("Option invalide, réessayez.")