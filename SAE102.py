from math import *
from json import *
from s101 import *  


#----------------------------------------Question 1
def create_answers_from_text_file(nom_fichier):
    """
    Crée un dictionnaire de réponses
    à partir d'un fichier texte
    """
    
    rep = {}

    f = open(nom_fichier)
    lignes = f.readlines()
    f.close()

    i = 0
    while i < len(lignes):
        cut = lignes[i].strip().split("/")
        nom = cut[0]
        answer_str = cut[1]
        answer = []
        j = 0
        answer_split = answer_str.split("/")
        while j < len(answer_split):
            answer.append(int(answer_split[j]))
            j += 1
        rep[nom] = answer
        i += 1
    return rep


#----------------------------------------Question 2


def Euclidean_distance(rep1, rep2):
    """
    Calcule la distance euclidienne entre
    les deux réponses rep1 et rep2
    """
    
    final = 0
    for i in range(len(rep1)):
        final += (rep1[i] - rep2[i])**2
    return sqrt(final)


#----------------------------------------Question 3


def Euclidean_house(answer, ref):
    """"
    Cette fonction retourne la maison
    la plus proche de answer
    """
    # On initialise la distance minimale avec la première référence
    dist_init = Euclidean_distance(ref[0]["answer"], answer)
    i = 0

    #On initialise la maison la plus proche avec la première référence
    house = ref[0]["house"]

    # On parcourt toutes les références pour trouver la plus proche et sa maison
    for dico in ref:
        dist_actu = Euclidean_distance(dico["answer"], answer)
        if dist_actu <= dist_init:
            house = dico["house"]
            dist_init = dist_actu

    return house
   

#----------------------------------------Question 4


def Euclidean_repartition(rep, ref):
    """
    Attribue une maison à chaque élève
    du dictionnaire rep à partir
    des références ref.
    """
    result = {}
    
    # On parcourt tous les élèves et on leur attribue une maison
    for nom in rep:
        maison = Euclidean_house(rep[nom], ref)
        result[nom] = maison
    
    return result


f = open("houses_ref.json", "r")
reference = load(f)
f.close()

reponses = create_answers_from_text_file("questionnaire_premiere_annee_10q.txt")

rep_euc = Euclidean_repartition(reponses, reference)

affection = lecture_reponses("questionnaire_premiere_annee.txt")
repartition = repartition(affection)

g = open("affectation_premiere_annee.json", "r")
rep_choixpeau = load(g)
g.close()

print(nb_erreurs(repartition, rep_choixpeau)*100/len(rep_choixpeau))  #Nous avons un pourcentage d'erreurs qui est d'environ 57.2%
print(nb_erreurs(rep_euc, rep_choixpeau)*100/len(rep_choixpeau))      #Ici, le pourcentage d'erreurs est plus faible, il est d'environ 19.35%

#Nous pouvons remarquer que le nombre d'erreurs est plus faible grace à la distance euclidienne.
#Cette méthode est par conséquent plus efficace que la méthode de la SAE S101.


#----------------------------------------Question 5

# On utilise plus de références pour chaque maison afin d'améliorer la précision de la distance euclidienne.
z = open("houses_ref_multiples.json", "r")
reference = load(z)
z.close()

rep_euc2 = Euclidean_repartition(reponses, reference)

print(nb_erreurs(rep_euc2, rep_choixpeau)*100/len(rep_choixpeau))

#Les résultats sont meilleurs car on a plus de références pour chaque maison, donc la distance euclidienne est plus précise.

#----------------------------------------Question 6


def insertion_position_NN(answer, ref, neighbors):
    """
    Retourne la position où insérer ref
    pour que neighbors reste trié du plus
    proche au moins proche
    """
    dist_ref = Euclidean_distance(answer, ref["answer"])
    # On parcourt les voisins pour trouver la position d'insertion
    i = 0
    while i < len(neighbors):
        dist_i = Euclidean_distance(answer, neighbors[i]["answer"])
        if dist_ref < dist_i:
            return i
        i += 1

    return len(neighbors)


#----------------------------------------Question 7


def insertion_NN(answer, ref, neighbors, k):
    """
    Insère ref dans neighbors si possible
    en respectant la taille maximale k
    """

    # On trouve la position d'insertion et on l'insère si besoin
    pos = insertion_position_NN(answer, ref, neighbors)

    if pos < k:
        neighbors.insert(pos, ref)
        if len(neighbors) > k:
            neighbors.pop()
    
    return neighbors

#----------------------------------------Question 8


def NN(answer, ref, k):
    """
    Retourne les k plus proches voisins
    triés du plus proche au moins proche
    """
    neighbors = []

    # On parcourt toutes les références et on insère chacune d'entre elles
    i = 0
    while i < len(ref):
        insertion_NN(answer, ref[i], neighbors, k)
        i += 1

    return neighbors


#----------------------------------------Question 9


def NN_house(neighbors):
    """
    Cette fonction retourne la maison la plus
    représentée parmi les voisins
    """
    compteur = {"Gryffondor": 0, "Poufsouffle": 0, "Serdaigle": 0, "Serpentard": 0}

    # On compte le nombre d’occurrences de chaque maison
    i = 0
    while i < len(neighbors):
        house = neighbors[i]["house"]
        compteur[house] += 1
        i += 1

    max_compteur = 0

    # On cherche le nombre maximum d’occurrences
    for house in compteur:
        if compteur[house] > max_compteur:
            max_compteur = compteur[house]

    # On récupère toutes les maisons au max
    maisons_max = []
    for house in compteur:
        if compteur[house] == max_compteur:
            maisons_max.append(house)

    # S’il n’y en a qu’une, on la retourne
    if len(maisons_max) == 1:
        return maisons_max[0]

    # Sinon, on prend celle du plus proche voisin
    i = 0
    while i < len(neighbors):
        if neighbors[i]["house"] in maisons_max:
            return neighbors[i]["house"]
        i += 1


#----------------------------------------Question 10


def NN_repartition(rep, ref, k):
    """
    Attribue une maison à chaque élève
    du dictionnaire rep à partir
    des références ref en utilisant
    les k plus proches voisins.
    """
    
    repartition_NN = {}
    #On parcourt chaque nom dans le dictionnaire
    for eleve in rep:
        #On récupère la réponse associee à ce nom.
        reponse_eleve = rep[eleve]
        #On trouve les k voisins.
        neighbors = NN(reponse_eleve, ref, k)
        #On détermine la maison.
        maison_choisie = NN_house(neighbors)
        #On enregistre le résultat dans le nouveau dictionnaire.
        repartition_NN[eleve] = maison_choisie

    return repartition_NN

k1 = (NN_repartition(reponses, reference, 1))
k2 = (NN_repartition(reponses, reference, 2))
k3 = (NN_repartition(reponses, reference, 3))
k4 = (NN_repartition(reponses, reference, 4))
k5 = (NN_repartition(reponses, reference, 5))
print(nb_erreurs(k1, rep_choixpeau)*100/len(rep_choixpeau)) #Le pourcentage d'erreurs est d'environ 16.12%
print(nb_erreurs(k2, rep_choixpeau)*100/len(rep_choixpeau)) #Le pourcentage d'erreurs est d'environ 16.12%
print(nb_erreurs(k3, rep_choixpeau)*100/len(rep_choixpeau)) #Le pourcentage d'erreurs est d'environ 2.41%
print(nb_erreurs(k4, rep_choixpeau)*100/len(rep_choixpeau)) #Le pourcentage d'erreurs est d'environ 9.68%
print(nb_erreurs(k5, rep_choixpeau)*100/len(rep_choixpeau)) #Le pourcentage d'erreurs est d'environ 12.10%
#Le pourcentage d'erreur avec cette nouvelle méthode de répartition avec k = 3, k = 4 et k = 5 est inférieur au pourcentage d'erreurs de la méthode précédente.
#Cette méthode avec k = 3 possède le pourcentage d'erreurs le plus faible.