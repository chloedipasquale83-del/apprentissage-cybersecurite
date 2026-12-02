compteur = 1
while compteur <= 3:
    print(f"Essai numéro {compteur}")
    mot_de_passe = input("mot de passe : ")
    if mot_de_passe == "poney123":
        print("Accès autorisé")
        break
    else:
        print("Accès refusé")
        compteur = compteur + 1
        if compteur >3:
            print("Trop d'essais, compte bloqué")
        else:
            print("essai encore")


