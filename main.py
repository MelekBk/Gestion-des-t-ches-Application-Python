taches = []


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre:
        taches.append(titre)
        print("Tâche ajoutée.")
    else:
        print("Le titre ne peut pas être vide.")


def afficher_taches():
    if not taches:
        print("Aucune tâche pour le moment.")
        return
    for i, titre in enumerate(taches, start=1):
        print(f"{i}. {titre}")


def menu():
    while True:
        print("\n--- Gestion des tâches ---")
        print("1. Ajouter une tâche")
        print("2. Afficher les tâches")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu()
