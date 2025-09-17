"""
Jeu de devinette
Louka Harrisson 406
Ce code demande à l'utilisateur de deviner un nombre entre 0 et 10 que l'ordinateur choisi aleatoirement.
Lorsque l'utilisateur devine, l'ordi lui dit si le nombre est trop grand ou trop petit ou si il a la bonne réponse.
Une fois le nombre deviné, l'ordi propose de rejouer et l'utilisateur peut rejouer ou abandonner.
"""
import random

x = random.randint(0, 10)
nb_essai = 0

print("J'ai choisi un nombre entre 0 et 100. À vous de le deviner...")

while True:
    nombre = int(input("Entrez votre essai:"))
    nb_essai += 1

    if nombre > x:
        print("Mauvais choix, le nombre est trop grand")

    elif nombre < x:
        print("Mauvais choix, le nombre est trop petit")

    elif nombre == x:
        print("Bravo! Vous avez reussi en", nb_essai, "essais")
        rejouer = input("Voulez vous rejouer? oui/non")
        if rejouer == "oui":
            x = random.randint(0, 10)
            nb_essai = 0

        elif rejouer == "non":
            print("Merci d'avoir jouer!")
            break
