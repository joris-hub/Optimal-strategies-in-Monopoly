import numpy as np
import matplotlib.pyplot as plt
import time
import copy

nbre_cases = 40
nombre_etats = 120

def verif_stocha (m):
    for i in range (120):
        print(sum(m[i]))

def controle_etat(controle, etat_actuel, etat_suivant, proba):
    if controle:
        print("La proba de passer de l'état", etat_actuel, "à l'état", etat_suivant, "est de", proba)
        time.sleep(1)

def trace_graphe(graphe, y, x):
    y_positions = range(len(x))

    graphe.barh(y_positions, y, align='center', alpha=0.7)
    graphe.set_yticks(y_positions)
    graphe.set_yticklabels(x)

    graphe.xaxis.tick_bottom()

def trace_graphe_tri(graphe, y, x): # tri décroissant
    sorted_indices = sorted(range(len(y)), key=lambda k: y[k], reverse=True)
    sorted_x_labels = [x[i] for i in sorted_indices]
    sorted_y_values = [y[i] for i in sorted_indices]

    y_positions = range(len(sorted_x_labels))

    graphe.barh(y_positions, sorted_y_values, align='center', alpha=0.7)
    graphe.set_yticks(y_positions)
    graphe.set_yticklabels(sorted_x_labels)

    graphe.xaxis.tick_bottom()

#--------
matrice_des = np.zeros((nombre_etats, nombre_etats)) # donne une matrice de taille 120x120 remplie de 0
controle = False
# on ordonne les lignes de la matrice avec les etats classiques au debut, par nombre de doubles croissant, et à la fin les états liés à la prison
for position_dep in range (nbre_cases - 1): # comme on met la prison à la fin, on a 39 positions différentes
    for doubles_dep in range (3):
        for de1 in range (1,7):
            for de2 in range (1,7):
                etat_actuel = position_dep + doubles_dep*39 
                v = de1 + de2 
                position_suivante = (position_dep + v)%39
                if de1 == de2 :
                    if doubles_dep + 1 != 3: # si c'est pas le 3eme double, se déplace juste
                        etat_suivant = position_suivante + (doubles_dep + 1)*39
                        matrice_des[etat_actuel][etat_suivant] = 1/36
                    elif doubles_dep + 1 == 3:
                        etat_suivant = 117 # en prison si c'est le 3eme double
                        matrice_des[etat_actuel][etat_suivant] = 1/6 # de1 a une valeur fixée. Il y a 1/6 chance pour que de2 tombe sur la même valeur. On fait l'opération uniquement quand de2 = de1, on aurait pu la faire pour chaque valeur de de2. Ca changerait rien, car etat_actuel et etat_suivant bougeraient pas 
                        controle_etat(controle, etat_actuel, etat_suivant, 1/6)
                else:
                    etat_suivant = position_suivante + doubles_dep * 39 # déplacement classique
                    if v in [3, 4, 10, 11]:
                        matrice_des[etat_actuel][etat_suivant] = 1/18
                        controle_etat(controle, etat_actuel, etat_suivant, 1/18)
                    if v in [5, 6, 8, 9]:
                        matrice_des[etat_actuel][etat_suivant] = 1/9
                        controle_etat(controle, etat_actuel, etat_suivant, 1/9)
                    elif v == 7:
                        matrice_des[etat_actuel][etat_suivant] = 1/6
                        controle_etat(controle, etat_actuel, etat_suivant, 1/6)
    controle = False


for etat_actuel in [117, 118, 119]: # gestion des états de la prison
    for de1 in range (1,7):
        for de2 in range (1,7):
            v = de1 + de2
            if etat_actuel != 119:
                if de1 == de2 :
                    etat_suivant = 10 + v
                    matrice_des[etat_actuel][etat_suivant] = 1/36
                else:
                    etat_suivant = etat_actuel + 1
                    matrice_des[etat_actuel][etat_suivant] = 5/6
            else:
                etat_suivant = 10
                matrice_des[etat_actuel][etat_suivant] = 1

# on obtient une matrice 120x120, partant de la case départ, et avec la gestion de la prison à la fin
# ----------------------
matrice_cartes = np.zeros((nombre_etats, nombre_etats))

for position_dep in range(nbre_cases - 1):
    for doubles_dep in range (3): # doubles_dep différent de 3 car sinon on serait en prison
        etat_actuel = position_dep + doubles_dep*39
        if position_dep not in [2, 7, 17, 22, 33, 36]:
            matrice_cartes[etat_actuel][etat_actuel] = 1
        elif position_dep in [7, 22, 36]: # case chance
            matrice_cartes[etat_actuel][etat_actuel] = 9/16
            matrice_cartes[etat_actuel][11 + doubles_dep*39] = 1/16 # la villette
            matrice_cartes[etat_actuel][0 + doubles_dep*39] = 1/16 # retour à la case départ
            matrice_cartes[etat_actuel][24 + doubles_dep*39] = 1/16 # henri martin
            matrice_cartes[etat_actuel][5 + doubles_dep*39] = 1/16 # montparnasse
            matrice_cartes[etat_actuel][38 + doubles_dep*39] = 1/16 # rue de la paix
            matrice_cartes[etat_actuel][117] = 1/16 # prison
            matrice_cartes[etat_actuel][position_dep - 3 + doubles_dep*39] = 1/16
        elif position_dep in [2, 17, 33]:
            matrice_cartes[etat_actuel][etat_actuel] = 14/16
            matrice_cartes[etat_actuel][0 + doubles_dep*39] = 1/16
            matrice_cartes[etat_actuel][117] = 1/16

matrice_cartes[117][117] = 1
matrice_cartes[118][118] = 1
matrice_cartes[119][119] = 1

# ------------------

matrice_transition = np.dot(matrice_des, matrice_cartes)

distrib_iteree = []
for i in range (120): # on crée la distrib initiale (le joueur est sur la case départ)
    if i == 0 :
        distrib_iteree.append(1)
    else:
        distrib_iteree.append(0)

distrib_statio = np.linalg.matrix_power(matrice_transition, 10000)
print(distrib_statio)
n = 0
#verif_stocha(distrib_statio)

matrice_test_nombre_tours = copy.deepcopy(matrice_transition)
while np.linalg.norm(matrice_test_nombre_tours - distrib_statio) > 1e-1: # utilisation d'une norme et d'une tolérance
    matrice_test_nombre_tours = np.dot(matrice_test_nombre_tours, matrice_transition)
    n += 1

print("Distribution stationnaire atteinte au bout de", n, "tours")

#-------------- calcul des probas de tomber sur chaque case (moyenne de chaque colonne, c'est alors la proba moyenne de transitionner vers la case correspondant à la colonne)
moyenne_cases = []
controle2 = False
for j in range (39): # on part d'un état sans doubles, i est la ligne de laquelle on part
    somme = 0
    for doubles in range (3): # on parcourt le nombre de doubles possibles
        for i in range (120): # on somme les probas de la colonne j
            somme += distrib_statio[i][j + doubles * 39]
    moyenne_cases.append(somme/(120*3)) # on ajoute la moyenne à la liste
    controle2 = False
somme = 0
for j in range (117, 120) :
    for i in range (120):
        somme += distrib_statio[i][j]
moyenne_cases.append(somme/(120*3)) # la dernière donnée correspond donc à la prison
#print(len(moyenne_cases)) # c'est 40

# ----------- calcul des probas de tomber sur groupe donné
indices_suppr = [0, 2, 4, 7, 10, 17, 20, 22, 32, 35, 37, 39]
moyenne_prop = copy.deepcopy(moyenne_cases)
for i in sorted(indices_suppr, reverse = True): # commencer par l'indice le plus grand, car sinon les indices ne sont plus "valables" (la longueur de la liste diminue)
    moyenne_prop.pop(i) # on obtient une liste contenant uniquement les propriétés

indice_gare_a_deplacer = [2, 10, 17, 25] # on veut mettre les compagnies de service et les gares à la fin. A faire en 2 fois car compagnies et gares "s'intersectent"
elements_a_deplacer = [moyenne_prop[i] for i in indice_gare_a_deplacer] # créé une sous-liste avec les éléments à déplacer
moyenne_prop = [valeur for i, valeur in enumerate(moyenne_prop) if i not in indice_gare_a_deplacer] # supprime les éléments à déplacer de leur position actuelle
moyenne_prop.extend(elements_a_deplacer) # l'ordre des gares est bien conservé

indice_compagnie_a_deplacer = [6, 17] # prise en compte du déplacement des gares. Les indices ont été vérifiés
elements_a_deplacer = [moyenne_prop[i] for i in indice_compagnie_a_deplacer]
moyenne_prop = [valeur for i, valeur in enumerate(moyenne_prop) if i not in indice_compagnie_a_deplacer]
moyenne_prop.extend(elements_a_deplacer)

marron = moyenne_prop [:2] # on sort d'abord les groupes de 2
bleu_fonce = moyenne_prop [20:22]
compagnies = moyenne_prop [22:24]
gares = moyenne_prop[24:]

del moyenne_prop[24:]
del moyenne_prop [22:24]
del moyenne_prop [20:22] # on décale de - 6 (les gares et les compagnies étaient avant les bleu foncé)
del moyenne_prop [:2]


marron = sum(marron)
bleu_fonce = sum(bleu_fonce)
compagnie = sum(compagnies)
gares = sum(gares)

taille_groupe = 3
nb_groupes = len(moyenne_prop) // taille_groupe

probas_groupes = []
for i in range(nb_groupes):
    sous_liste = moyenne_prop[i * taille_groupe: (i + 1) * taille_groupe]
    probas_groupes.append(sum(sous_liste))
probas_groupes[0:0] = [marron] # ajoute la liste (ici qui contient un élément) au début de probas_groupess
probas_groupes.append(bleu_fonce)
probas_groupes.append(gares)
probas_groupes.append(compagnie)

# ------------ Graphe des probas individuelles et pour les couleurs

plateau = ["Départ","Belleville","Communauté 1","Lecourbe","Impôt sur le revenu","Montparnasse","Vaugirard","Chance 1","Courcelles","République","Visite prison","La Villette","Ampoule","Neuilly","Paradis","Lyon","Mozart","Communauté 2","Saint-Michel","Pigalle","Parking gratuit","Matignon","Chance 2","Malsherbes","Henri-Martin","Nord","Saint Honoré","La Bourse","Robinet","Lafayette","Breteuil","Foch","Communanuté 3","Capucines","Saint-Lazare","Chance 3","Champs-élysées","Impôt de luxe","La Paix", "Prison"]
groupes = ["Marron", "Bclair", "Rose", "Orange", "Rouge", "Jaune", "Vert", "Bfoncé", "Gares", "Services"]

fig, ax = plt.subplots(1, 2, figsize = (17, 7))

graphe1 = ax[0]
graphe2 = ax[1]

trace_graphe_tri(graphe1, moyenne_cases, plateau)

graphe2.bar(groupes, probas_groupes, width = 0.3)
graphe2.set_xticklabels(groupes)
# Affichage du graphique
plt.show()