
chaine = input("Veiller saisir une phrase svp : \n");
print("\n")

minuscule = chaine.casefold()
print(minuscule)
print("\n")

liste_de_Mots = chaine.split()
print(liste_de_Mots)

nbre_Mots = len(liste_de_Mots)
print("le nombre de mots est : ", nbre_Mots)
print("\n")

def mot_long(chaine):
    liste_de_Mots1 = chaine.split()    
    longue = ""
    
    for i in liste_de_Mots:
        if len(i) > len (liste_de_Mots1) :
            longue = i;
    
    return longue
print(mot_long(chaine))


def nbre_voyelle (chaine):
    minuscule = chaine.casefold()
    voyelle = "a, e, i, u, o, y"
    cpt = 0
    for lettre in chaine :
        if lettre in voyelle :
            cpt = cpt+1
    return cpt
print(nbre_voyelle(chaine))


print("/n")  
print("/n")  
print("/n")  


nouv_Phrase = input ("Veiller saisir une nouvelle phrase :")

def transformer_phrase(nouv_phrase):
    mots = nouv_phrase.split()
    resultat = []
    for i in mots:
        if len(i) % 2 == 0:
            resultat.append(i.capitalize())
        else:
            resultat.append(i)
    
    return resultat.append()




