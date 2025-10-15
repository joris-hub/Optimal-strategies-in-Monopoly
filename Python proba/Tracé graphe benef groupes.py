import matplotlib.pyplot as plt
import numpy as np
import copy
import Matrice_et_graphes_probas as mat

cases = ["Belleville", "Lecourbe", "Montparnasse","Vaugirard", "Courcelles","République", "La Villette","Ampoule","Neuilly","Paradis","Lyon","Mozart", "Saint-Michel","Pigalle", "Matignon", "Malsherbes","Henri","Nord","Saint Honoré","La Bourse","Robinet","Lafa","Breteuil","Foch", "Capucines","Saint-Lazare", "Champs élysées", "La Paix"]

groupes = mat.groupes
probas_groupes = mat.probas_groupes

tarif_simple_groupes = [6, 13.3, 21.3, 29.3, 37.3, 45.3, 53.3, 85, 200, 70] # on prend le tarif moyen, à nombre de maisons fixé (ici 0)
tarif_1_groupes = [15, 33.3, 53.3, 73.3, 93.3, 113.3, 136.6, 125, 200, 70] # groupe complet
tarif_2_groupes = [45, 93.3, 160, 206.7, 266.7, 340, 410, 550, 200, 70] # une maison
tarif_3_groupes = [135, 280, 466.7, 567, 717, 817, 934, 1250, 200, 70]
tarif_4_groupes = [240, 417, 650, 767, 892, 992, 1133, 1500, 200, 70] 
tarif_full_groupes = [350, 567, 800, 967, 1067, 1167, 1317, 1750, 200, 70]

cout_dev_simple_groupes = [120, 320, 440, 560, 680, 800, 920, 750, 800, 300] # pour le groupe, les gares et compagnies restent à 800 et 300
cout_dev_1_groupes = [220, 470, 740, 860, 1130, 1250, 1520, 1150, 800, 300]
cout_dev_2_groupes = [320, 620, 1040, 1160, 1580, 1700, 2120, 1550, 800, 300]
cout_dev_3_groupes = [420, 770, 1340, 1460, 2030, 2150, 2720, 1950, 800, 300]
cout_dev_4_groupes = [520, 920, 1640, 1760, 2480, 2600, 3320, 2350, 800, 300] # 2350
cout_dev_full_groupes = [620, 1070, 1940, 2060, 2930, 3050, 3920, 2750, 800, 300]
# pour le moment, on fait "avancer" les gares et les compagnies comme les propriétés (à 1, les compagnies sont donc full dev)

def produit_listes(liste1, liste2):
    resultat = []
    for terme1, terme2 in zip(liste1, liste2):
        resultat.append(terme1 * terme2)
    return resultat
3333333333333333333333333333333
def div_listes(liste1, liste2):
    resultat = []
    for terme1, terme2 in zip(liste1, liste2): # zip créé une liste dont les éléments sont les couples (element liste1, element liste2)
        resultat.append(terme1 / terme2)
    return resultat

indices_suppr = [0, 2, 4, 7, 10, 17, 20, 22, 32, 35, 37, 39]
moyenne_prop = copy.deepcopy(mat.moyenne_cases)
for i in sorted(indices_suppr, reverse = True): # commencer par l'indice le plus grand, car sinon les indices ne sont plus "valables" (la longueur de la liste diminue)
    moyenne_prop.pop(i) # on obtient une liste contenant uniquement les propriétés


gain_simple_groupes = produit_listes(probas_groupes, tarif_simple_groupes)
gain_1_groupes = produit_listes(probas_groupes, tarif_1_groupes)
gain_2_groupes = produit_listes(probas_groupes, tarif_2_groupes)
gain_3_groupes = produit_listes(probas_groupes, tarif_3_groupes)
gain_4_groupes = produit_listes(probas_groupes, tarif_4_groupes)
gain_full_groupes = produit_listes(probas_groupes, tarif_full_groupes)

benef_simple_groupes = div_listes(gain_simple_groupes, cout_dev_simple_groupes)
benef_1_groupes = div_listes(gain_1_groupes, cout_dev_1_groupes)
benef_2_groupes = div_listes(gain_2_groupes, cout_dev_2_groupes)
benef_3_groupes = div_listes(gain_3_groupes, cout_dev_3_groupes)
benef_4_groupes = div_listes(gain_4_groupes, cout_dev_4_groupes)
benef_full_groupes = div_listes(gain_full_groupes, cout_dev_full_groupes)

# ------------------- benef ou gain par groupe et nombre de maisons ------------------

def trace_graphe_groupes(positions, largeur_barre, dico, ylabel):
    plt.bar(positions, dico[0], width=largeur_barre, color = "brown", edgecolor='black')
    plt.bar(positions + largeur_barre, dico[1], width=largeur_barre, color = "#aec7e8", edgecolor='black')
    plt.bar(positions + (2*largeur_barre), dico[2], width=largeur_barre, color = "pink", edgecolor='black')
    plt.bar(positions + (3*largeur_barre), dico[3], width = largeur_barre, color = "orange", edgecolor='black')
    plt.bar(positions + (4*largeur_barre), dico[4], width = largeur_barre, color = "red", edgecolor='black')
    plt.bar(positions + (5*largeur_barre), dico[5], width = largeur_barre, color = "yellow", edgecolor='black')
    plt.bar(positions + (6*largeur_barre), dico[6], width = largeur_barre, color = "green", edgecolor='black')
    plt.bar(positions + (7*largeur_barre), dico[7], width = largeur_barre, color = '#1f77b4', edgecolor='black')
    plt.bar(positions + (8*largeur_barre), dico[8], width = largeur_barre, label = 'Gares', color = 'purple', edgecolor='black')
    plt.bar(positions + (9*largeur_barre), dico[9], width = largeur_barre, label = 'Compagnies', color = '#CFA4E8', edgecolor='black')

    plt.xlabel('Maisons')
    plt.ylabel(ylabel)
    plt.xticks(positions + (5*largeur_barre) , [0, 1, 2, 3, 4, 5])
    plt.legend()

    plt.show()

# --------- Tracé benef ou gain par groupe et par nombre de maisons. Graphe bâton, nombre de maisons en abscisses, pour chaque absicsse bâtons colorés de la couleur du groupe --------

# création de listes différentes (grouper les valeurs pour les maisons par groupe)
dico_benef = {0: benef_simple_groupes, 1: benef_1_groupes, 2:benef_2_groupes, 3:benef_3_groupes, 4:benef_4_groupes, 5:benef_full_groupes}
dico_gain = {0: gain_simple_groupes, 1: gain_1_groupes, 2: gain_2_groupes, 3: gain_3_groupes, 4: gain_4_groupes, 5:gain_full_groupes}

dico_benef_par_groupe = {i: [] for i in range(10)} # pour le moment on ignore les gares et les compagnies
dico_rentree_par_groupe = {i: [] for i in range(10)}

for k in range (10): # on parcourt les 8 valeurs de chaque benef_groupes
    for i in range (6):
        dico_benef_par_groupe[k].append(dico_benef[i][k]) # pour chaque couleur on ajoute le benef lié au nombre de maisons (i nombre de maisons, k rang de la couleur)

for k in range (10): # on parcourt les 8 valeurs de chaque benef_groupes
    for i in range (6):
        dico_rentree_par_groupe[k].append(dico_gain[i][k]) # pour chaque couleur on ajoute le benef lié au nombre de maisons (i nombre de maisons, k rang de la couleur)

positions = np.arange(6)
largeur_barre = 0.075
trace_graphe_groupes(positions, largeur_barre, dico_benef_par_groupe, "Bénéfice")
