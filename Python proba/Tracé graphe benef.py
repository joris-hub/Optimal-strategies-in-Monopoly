import matplotlib.pyplot as plt
import numpy as np
import copy
import Matrice_et_graphes_probas as mat

cases = ["Belleville", "Lecourbe", "Montparnasse","Vaugirard", "Courcelles","République", "La Villette","Ampoule","Neuilly","Paradis","Lyon","Mozart", "Saint-Michel","Pigalle", "Matignon", "Malsherbes","Henri","Nord","Saint Honoré","La Bourse","Robinet","Lafa","Breteuil","Foch", "Capucines","Saint-Lazare", "Champs élysées", "La Paix"] # j'ai sorti la prison

groupes = mat.groupes
probas_groupes = mat.probas_groupes

# pour les compagnies, on dit que comme la valeur moyenne du dé c'est 7, ça sera 7*le coef. On rentre les valeurs pour chaque nombre de maisons, et groupe ou pas
tarif_simple_prop = [2, 4, 25, 6, 6, 8, 10, 14, 10, 12, 25, 14, 14, 16, 18, 18, 20, 25, 22, 22, 14, 24, 26, 26, 28, 25, 35, 50] # la dernière donnée correspond à la prison (il faut s'aligner avec ce qu'on a fait avant)
tarif_1_prop = [10, 20, 50, 30, 30, 40, 50, 70, 50, 60, 50, 70, 70, 80, 90, 90, 100, 50, 110, 110, 70, 120, 130, 130, 150, 50, 175, 200]
tarif_2_prop = [30, 60, 100, 90, 90, 100, 150, 70, 150, 180, 100, 200, 200, 220, 250, 250, 300, 100, 330, 330, 70, 360, 390, 390, 450, 100, 500, 600]
tarif_3_prop = [90, 180, 150, 270, 270, 300, 450, 70, 450, 500, 150, 550, 550, 600, 700, 700, 750, 150, 800, 800, 70, 850, 900, 900, 1000, 150, 1100, 1400]
tarif_4_prop = [160, 320, 200, 400, 400, 450, 625, 70, 625, 700, 200, 750, 750, 800, 875, 875, 925, 200, 975, 975, 70, 1025, 1100, 1100, 1200, 200, 1300, 1700]
tarif_full_prop = [250, 450, 200, 550, 550, 600, 750, 70, 750, 900, 200, 950, 950, 1000, 1050, 1050, 1100, 200, 1150, 1150, 70, 1200, 1275, 1275, 1400, 200, 1500, 2000] # pour les gares, je pars de 25 à simple, puis j'augmente progressivement. Pareil pour les compagnies

tarif_simple_groupes = [6, 13.3, 21.3, 29.3, 37.3, 45.3, 53.3, 85, 200, 70] # on prend le tarif moyen, à nombre de maisons fixé (ici 0)
tarif_1_groupes = [15, 33.3, 53.3, 73.3, 93.3, 113.3, 136.6, 125, 200, 70] # groupe complet
tarif_2_groupes = [45, 93.3, 160, 206.7, 266.7, 340, 410, 550, 200, 70] # une maison
tarif_3_groupes = [135, 280, 466.7, 567, 717, 817, 934, 1250, 200, 70]
tarif_4_groupes = [240, 417, 650, 767, 892, 992, 1133, 1500, 200, 70] 
tarif_full_groupes = [350, 567, 800, 967, 1067, 1167, 1317, 1750, 200, 70]

cout_dev_simple_prop = [60, 60, 200, 100, 100, 120, 140, 150, 140, 160, 200, 180, 180, 200, 220, 220, 240, 200, 260, 260, 150, 280, 300, 300, 320, 200, 350, 400]
cout_dev_1_prop = [110, 110, 400, 150, 150, 170, 240, 300, 240, 260, 400, 280, 280, 300, 370, 370, 390, 400, 410, 410, 300, 430, 500, 500, 520, 400, 550, 600] # faut compter l'achat de l'autre propriété aussi (nécessaire pour avoir les maisons) ? Parce qu'en soit ça c'est plutôt compté dans le groupe_simple
cout_dev_2_prop = [160, 160, 600, 200, 200, 220, 340, 300, 340, 360, 600, 380, 380, 400, 520, 520, 540, 600, 560, 560, 300, 580, 700, 700, 720, 600, 750, 800]
cout_dev_3_prop = [210, 210, 800, 250, 250, 270, 440, 300, 440, 460, 800, 480, 480, 500, 670, 670, 690, 800, 710, 710, 300, 730, 900, 900, 920, 800, 950, 1000]
cout_dev_4_prop = [260, 260, 800, 300, 300, 320, 540, 300, 540, 560, 800, 580, 580, 600, 820, 820, 840, 800, 860, 860, 300, 880, 1100, 1100, 1120, 800, 1150, 1200]
cout_dev_full_prop = [310, 310, 800, 350, 350, 370, 640, 300, 640, 660, 800, 680, 680, 700, 970, 970, 990, 800, 1010, 1010, 300, 1030, 1300, 1300, 1320, 800, 1350, 1400] # on compte 800 pour le dev de la gare, mais c'est un peu bizarre. En fait, la gare possède pas autant de nuance de développement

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

def div_listes(liste1, liste2):
    resultat = []
    for terme1, terme2 in zip(liste1, liste2): # zip créé une liste dont les éléments sont les couples (element liste1, element liste2)
        resultat.append(terme1 / terme2)
    return resultat

indices_suppr = [0, 2, 4, 7, 10, 17, 20, 22, 32, 35, 37, 39]
moyenne_prop = copy.deepcopy(mat.moyenne_cases)
for i in sorted(indices_suppr, reverse = True): # commencer par l'indice le plus grand, car sinon les indices ne sont plus "valables" (la longueur de la liste diminue)
    moyenne_prop.pop(i) # on obtient une liste contenant uniquement les propriétés


gain_simple_prop = produit_listes(moyenne_prop, tarif_simple_prop)
gain_1_prop = produit_listes(moyenne_prop, tarif_1_prop)
gain_2_prop = produit_listes(moyenne_prop, tarif_2_prop)
gain_3_prop = produit_listes(moyenne_prop, tarif_3_prop)
gain_4_prop = produit_listes(moyenne_prop, tarif_4_prop)
gain_full_prop = produit_listes(moyenne_prop, tarif_full_prop)

gain_simple_groupes = produit_listes(probas_groupes, tarif_simple_groupes)
gain_1_groupes = produit_listes(probas_groupes, tarif_1_groupes)
gain_2_groupes = produit_listes(probas_groupes, tarif_2_groupes)
gain_3_groupes = produit_listes(probas_groupes, tarif_3_groupes)
gain_4_groupes = produit_listes(probas_groupes, tarif_4_groupes)
gain_full_groupes = produit_listes(probas_groupes, tarif_full_groupes)

benef_simple_prop = div_listes(gain_simple_prop, cout_dev_simple_prop)
benef_1_prop = div_listes(gain_1_prop, cout_dev_1_prop)
benef_2_prop = div_listes(gain_2_prop, cout_dev_2_prop)
benef_3_prop = div_listes(gain_3_prop, cout_dev_3_prop)
benef_4_prop = div_listes(gain_4_prop, cout_dev_4_prop)
benef_full_prop = div_listes(gain_full_prop, cout_dev_full_prop)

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
trace_graphe_groupes(positions, largeur_barre, dico_benef_par_groupe, "Benef")

# ---------------- Benef ou gain par propriété, pour un nombre de maisons. 6 graphes affichés, chacun associé à un nombre de maisons ------------------
''''fig, ax = plt.subplots(2, 4, figsize = (25, 15))

graphe1 = ax[0,0]; graphe2 = ax[0, 1]; graphe3 = ax[0, 2]; graphe4 = ax[0, 3]
graphe5 = ax[1, 0]; graphe6 = ax[1, 1]; graphe7 = ax[1, 2]; graphe8 = ax[1, 3]

dico_graphes = {0: graphe1, 1: graphe2, 2: graphe3, 3: graphe4, 4: graphe5, 5: graphe6} # chaque correspond au nombre de maisons
dico_rentree_prop = {0: gain_simple_prop, 1:gain_1_prop, 2:gain_2_prop, 3:gain_3_prop, 4:gain_4_prop, 5:gain_full_prop}
dico_benef_prop = {0: benef_simple_prop, 1: benef_1_prop, 2: benef_2_prop, 3: benef_3_prop, 4: benef_4_prop, 5: benef_full_prop}
dico_abscisses = {0: "0 maisons", 1: "1 maison", 2: "2 maisons", 3: "3 maisons", 4: "4 maisons", 5: "5 maisons"}


def trace_graphes_props (dico_graphes, dico_valeurs, abscisses, dico_abscisses):
    for i in range (6):
        mat.trace_graphe(dico_graphes[i], dico_valeurs[i], abscisses)
        dico_graphes[i].title.set_text(dico_abscisses[i])
    plt.show()

trace_graphes_props(dico_graphes, dico_benef_prop, cases, dico_abscisses)'''