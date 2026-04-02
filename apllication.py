import csv
import os

FICHIER = "livres.csv"

# creer fichier si n'existe pas
def initialiser_fichier():
    if not os.path.exists(FICHIER):
        with open(FICHIER, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Titre", "Auteur", "Prix", "Stock"])

# fonction pour ajouter livre
def ajouter_livre():
    id = input("ID: ")
    titre = input("Titre: ")
    auteur = input("Auteur: ")
    prix = float(input("Prix (DH): "))
    stock = int(input("Stock: "))

    with open(FICHIER, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([id, titre, auteur, prix, stock])

    print("Livre ajouté")

# afficher livres
def afficher_livres():
    print("Liste des livres:")
    with open(FICHIER, mode='r') as file:
        reader = csv.reader(file)
        for ligne in reader:
            print("ID:", ligne[0], "| Titre:", ligne[1], "| Prix:", ligne[3], "DH | Stock:", ligne[4])

# rechercher livre
def rechercher_livre():
    nom = input("Entrer titre: ")
    trouve = False

    with open(FICHIER, mode='r') as file:
        reader = csv.reader(file)
        for ligne in reader:
            if nom.lower() in ligne[1].lower():
                print("Trouvé:", ligne)
                trouve = True

    if not trouve:
        print("Livre non trouvé")

# supprimer livre
def supprimer_livre():
    id_sup = input("ID à supprimer: ")
    lignes = []

    with open(FICHIER, mode='r') as file:
        reader = csv.reader(file)
        for ligne in reader:
            if ligne[0] != id_sup:
                lignes.append(ligne)

    with open(FICHIER, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(lignes)

    print("Livre supprimé")

# vendre livre (1 unité)
def vendre_livre():
    id_v = input("ID livre: ")
    lignes = []

    with open(FICHIER, mode='r') as file:
        reader = csv.reader(file)
        for ligne in reader:
            if ligne[0] == id_v:
                stock = int(ligne[4])
                if stock > 0:
                    ligne[4] = str(stock - 1)
                    print("Vente ok")
                else:
                    print("Stock vide")
            lignes.append(ligne)

    with open(FICHIER, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(lignes)

# achat + facture
def acheter_livre():
    id_v = input("ID livre: ")
    quantite = int(input("Quantité: "))
    lignes = []
    trouve = False

    with open(FICHIER, mode='r') as file:
        reader = csv.reader(file)
        for ligne in reader:
            if ligne[0] == id_v:
                trouve = True
                stock = int(ligne[4])
                prix = float(ligne[3])

                if stock >= quantite:
                    total = prix * quantite
                    ligne[4] = str(stock - quantite)

                    print("----- FACTURE -----")
                    print("Livre :", ligne[1])
                    print("Prix :", prix, "DH")
                    print("Quantité :", quantite)
                    print("Total :", total, "DH")
                    print("-------------------")
                else:
                    print("Stock insuffisant")

            lignes.append(ligne)

    if not trouve:
        print("Livre non trouvé")

    with open(FICHIER, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(lignes)

# menu principal
def menu():
    initialiser_fichier()

    while True:
        print("\n--- MENU ---")
        print("1 Ajouter")
        print("2 Afficher")
        print("3 Rechercher")
        print("4 Supprimer")
        print("5 Vendre")
        print("6 Acheter")
        print("7 Quitter")

        choix = input("Choix: ")

        if choix == "1":
            ajouter_livre()
        elif choix == "2":
            afficher_livres()
        elif choix == "3":
            rechercher_livre()
        elif choix == "4":
            supprimer_livre()
        elif choix == "5":
            vendre_livre()
        elif choix == "6":
            acheter_livre()
        elif choix == "7":
            break
        else:
            print("Choix incorrect")

# lancer programme
menu()
