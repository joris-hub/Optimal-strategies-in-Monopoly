import Module as module

import random
import time
from collections import deque
import copy

# ---------- Définition des classes
class Player:
    def __init__(self, name, groupes_cibles, agressivité):
        self.name = name
        self.money = 1500
        self.bought = []
        self.position = 0 # position de 0 à 39
        self.sortie = False
        self.prison = False
        self.compte_tours_prison = 0
        self.maisons = 0
        self.hotels = 0
        self.compte_double = 0
        self.depl_prop = 0
        self.depl_enchere = 0
        self.argent_graphe = []
        self.prop_graphe = [0]
        self.ajout_prop_graphe = True
        self.groupes_cibles_init = groupes_cibles
        self.groupes_cibles = copy.deepcopy(groupes_cibles)
        self.groupes_gene = [] # utile que pour agressivité 2 et 3
        self.agressivité = agressivité
        self.groupes_cibles_completes = []
    def roll_dice (self):
        de1 = random.randint(1, 6)
        de2 = random.randint(1, 6)
        return de1, de2
    def move (self, steps): # case départ pas prise en compte ici
        self.position = (self.position + steps)%40

    def strategie (self, property): # la fonction stratégie
        if property.groupe in self.groupes_cibles or property.groupe in self.groupes_gene: # achète aussi bien pour géner que pour son propre bénef
            module.achat_prop(property, self, groupe2, groupe3, dico_groupes)
            self.prop_graphe.append(self.prop_graphe[len(self.prop_graphe)-1] + 1)
            self.ajout_prop_graphe = False
            print(self.name, "a acheté", property.name, "car c'est sa stratégie")

            for groupe in self.groupes_cibles: # actualisation des groupes cibles complétés
                compte = 0
                for prop in self.bought : # si parmi les propriétés achetées y en a dans ce groupe, on ajoute 1 à compte
                    if prop.groupe == groupe : 
                        compte +=1
                if groupe in groupe2: # selon le type de groupe, on vérifie si le groupe est complet
                    if compte == 2 :
                        if groupe not in self.groupes_cibles_completes:
                            self.groupes_cibles_completes.append(groupe)
                else:
                    if compte == 3:
                        if groupe not in self.groupes_cibles_completes :
                            self.groupes_cibles_completes.append(groupe)
            return "Achat"
        elif self.groupes_cibles == []:
            module.achat_prop(property, self, groupe2, groupe3, dico_groupes)
            self.prop_graphe.append(self.prop_graphe[len(self.prop_graphe)-1] + 1)
            self.ajout_prop_graphe = False
            print(self.name, "a acheté", property.name, "car il veut tout acheter")
            return "Achat"
            

    def verif_switch_strategie (self): # vérifie si le joueur a complété son groupe jusqu'à avoir 3 maisons sur chaque propriété.
        groupes_3maisons = []
        for groupe in self.groupes_cibles_completes:
            compte_maisons = 0
            for prop in self.bought :
                if prop.groupe == groupe :
                    compte_maisons += prop.maisons
            if groupe in groupe2 and compte_maisons >= 6: # comme l'homogénéité des maisons est forcée, il suffit de compter le nombre de maisons sur le groupes pour savoir si chaque propriété a au moins 3 maisons sur elle
                groupes_3maisons.append(groupe)
                #print("Nombre de maisons sur le groupe", groupe, ":", compte_maisons, "donc groupes_3maisons est :", groupes_3maisons)
            elif groupe in groupe3 and compte_maisons >= 9:
                groupes_3maisons.append(groupe)
                #print("Nombre de maisons sur le groupe", groupe, ":", compte_maisons, "donc groupes_3maisons est :", groupes_3maisons)
            else:
                return False
        return groupes_3maisons

    def switch_strategie (self, groupe): # EN ARGUMENT ON MET LE GROUPE, UNIQUEMENT BESOIN DE CETTE INFO
        if len(self.groupes_cibles) < len(tout): # si le joueur a déjà tout comme cible, on change pas sa liste de groupes ciblés
            if self.groupes_cibles_init != [] : # si à la base il avait un ojectif de groupe
                # enlève en cible le groupe qu'il s'est fait volé, et choisi le suivant de rentabilité la plus élevée si possible
                indices = []
                for groupe_renta in renta_décroissante:
                    if groupe_renta in self.groupes_cibles :
                        indices.append(renta_décroissante.index(groupe_renta))
                self.groupes_cibles.remove(groupe)
                if (min(indices) - 1) > -1 : # si il y a un groupe disponible avant dans la liste
                    self.groupes_cibles.append(renta_décroissante[min(indices) - 1])
                elif (max(indices) + 1) < 8: # à défaut, si il y a un groupe disponible après dans la liste
                    self.groupes_cibles.append(renta_décroissante[max(indices) + 1])
                print("Nouveaux groupes ciblés par", self.name, ":", self.groupes_cibles)

    def reaction_adversaire (self, players, property):
        for player in players:
            if player.name != self.name : # PARTIE REACTION
                if property.groupe in player.groupes_cibles : # pas la peine de rajouter groupes_gene car c'est justement le but de vouloir acheter le même groupe que l'adversaire
                    if self.agressivité == 0 or self.agressivité == 2:
                        player.switch_strategie(property.groupe)
                    if self.agressivité == 1 :
                        pass

class Property :
    def __init__(self, name, price, loyer_liste, prix_maison, groupe): # prix maison dépend que de la ligne, possibilité d'optimiser
        self.name = name
        self.price = price
        self.loyer_liste = loyer_liste
        self.prix_maison = prix_maison
        self.loyer_actuel = loyer_liste[0]
        self.groupe = groupe
        self.owner = None
        self.groupe_tot = None
        self.maisons = 0
    def gestion (self, choix, uniforme): #modifier le loyer de la propriété selon nbre de maisons/y a le même nombre de maisons partout. booléen
        if self.groupe_tot :
            self.loyer_actuel = self.loyer_liste[1]
        if self.owner != None and uniforme: # uniforme sert à dire si le joueur possède bien toutes les propriétés
            self.loyer_actuel = self.loyer_liste [choix + 1] # liste loyers [2, 4, 10, 30, 90, 160, 250]

class Groupe_dico: #permet de créer des dicos itérativement
    def __init__ (self, name, dico):
        self.name = name
        self.dico = dico

class Gare :
    def __init__(self, name, loyer_liste):
        self.name = name
        self.groupe = None
        self.owner = None
        self.price = 200
        self.owner = None
        self.loyer_liste = loyer_liste
        self.loyer_actuel = loyer_liste[0]
    def gestion (self, nombre): #modifier le loyer de la propriété selon nbre de maisons/groupe complet. booléen
        self.loyer_actuel = self.loyer_liste[nombre-1]

class Service:
    def __init__(self, name, price, liste_mult):
        self.owner = None
        self.name = name
        self.price = price
        self.liste_mult = liste_mult
        self.mult = 4
        self.groupe = "Service"

class Commu:
    def __init__ (self, cartes):
        self.pile = deque(cartes) # à gauche la carte prête à être piochée
    def gestion (self):
        pioche = self.pile.popleft()
        self.pile.append(pioche)
        return pioche
    
class Chance:
    def __init__ (self, cartes):
        self.pile = deque(cartes) # à gauche la carte prête à être piochée
    def gestion (self):
        pioche = self.pile.popleft()
        self.pile.append(pioche)
        return pioche

class Taxe:
    def __init__(self, tarif):
        self.tarif = tarif

class Prison:
    def __init__(self):
        pass

class Neutre:
    def __init__(self):
        pass


# -------- Définition des données du monop
    
billets_total = 21130

# rentrée des loyers et cartes spéciales
loyers_gare = [25, 50, 100, 200]

commu_gains = ["Gain 1", "Gain 2", "Gain 3", "Gain 4", "Gain 5", "Gain 6", "Gain 7", "Gain 8"]
commu_pertes = ["Perte 1", "Perte 2", "Perte 3"]
commu_déplacements = ["Case départ", "Prison"] #position de la prison/position de la case départ
commu_bonus = ["Anniversaire", "Travaux"] #anniversaire, inutile de mettre sortie gratuite

liste_commu = commu_gains + commu_pertes + commu_déplacements + commu_bonus
random.shuffle(liste_commu) # mélange le paquet

commu_dico = {"Gain 1": 10, "Gain 2": 20, "Gain 3": 25, "Gain 4": 50, "Gain 5": 100, "Gain 6": 100, "Gain 7": 100, "Gain 8": 200, "Perte 1": 50, "Perte 2": 50, "Perte 3": 100}
commu_dico_déplacements = {"Case départ": 0, "Prison": 10}

commu_dico.update(commu_dico_déplacements) # fusionne les dictionnaires

chance_gains = ["Gain 1", "Gain 2"]
chance_pertes = ["Perte 1"]
chance_bonus = ["Admin", "Travaux"] #perte de 50 pour administration
chance_déplacements_classiques = ["Case départ", "Montparnasse", "La Villette", "Henri-Martin", "La Paix", "Reculer", "Prison"] # pas de "payer 2 fois le loyer demandé"
chance_déplacements_doubles = ["Gare_pp", "Gare_pp", "Service_pp"]


liste_chance = chance_gains + chance_pertes + chance_bonus + chance_déplacements_classiques + chance_déplacements_doubles
random.shuffle(liste_chance) #mélange le paquet

chance_dico = {"Gain 1": 50, "Gain 2": 150, "Perte 1": 15, "Case départ": 0, "Montparnasse": 5, "La Villette": 11, "Henri-Martin": 24, "La Paix": 39, "Reculer": -3, "Prison": 10, "Gare_pp": [5, 15, 25, 35], "Gare_pp": [5, 15, 25, 35], "Service_pp": [12, 28]}

commu = Commu(liste_commu) #on veut fixer une pile
chance = Chance(liste_chance)

liste_mult = [4, 10]
ampoule = Service("Ampoule", 150, liste_mult)
robinet = Service("Robinet", 150, liste_mult)


liste_prop = [Neutre, Property("Belleville", 60, [2, 4, 10, 30, 90, 160, 250], 50, "Marron"), commu, Property("Lecourbe", 60, [4, 8, 20, 60, 180, 320, 450], 50, "Marron"), Taxe(200), Gare("Montparnasse", loyers_gare), Property("Vaugirard", 100, [6, 12, 30, 90, 270, 400, 550], 50, "Bleu clair"), chance,  Property("Courcelles", 100, [6, 12, 30, 90, 370, 400, 550], 50, "Bleu clair"), Property("Republique", 120, [8, 16, 40, 100, 300, 450, 600], 50, "Bleu clair"), 
Neutre, 
Property("La Villette", 140, [10, 20, 50, 150, 450, 625, 750], 100, "Rose"), ampoule, Property("Neuilly", 140, [10, 20, 50, 150, 450, 625, 750], 100, "Rose"), Property("Paradis", 160, [12, 24, 60, 180, 500, 700, 900], 100, "Rose"), Gare("Lyon", loyers_gare), Property("Mozart", 180, [14, 28, 70, 200, 550, 750, 950], 100, "Orange"), commu, Property("Saint-Michel", 180, [14, 28, 70, 200, 550, 750, 950], 100, "Orange"), Property("Pigalle", 200, [16, 32, 80, 220, 600, 800, 1000], 100, "Orange"), Neutre, 
Property("Matignon", 220, [18, 36, 90, 250, 700, 875, 1050], 150, "Rouge"), chance, Property("Malesherbes", 220, [18, 36, 90, 250, 700, 875, 1050], 150, "Rouge"), Property("Henri-Martin", 240, [20, 40, 100, 300, 750, 925, 1100], 150, "Rouge"), Gare("Nord", loyers_gare), Property("Saint-Honoré", 260, [22, 44, 110, 330, 800, 975, 1150], 150, "Jaune"), Property("La Bourse", 260, [22, 44, 110, 330, 800, 975, 1150], 150, "Jaune"), robinet, Property("La Fayette", 280, [24, 48, 120, 360, 850, 1025, 1200], 150, "Jaune"), Prison(), 
Property("Breteuil", 300, [26, 52, 130, 390, 900, 1100, 1275], 200, "Vert"), Property("Foch", 300, [26, 52, 130, 390, 900, 1100, 1275], 200, "Vert"), commu, Property("Capucines", 320, [28, 56, 150, 450, 1000, 1200, 1400], 200, "Vert"), Gare("Saint-Lazare", loyers_gare), chance, Property("Champs-Elysées", 350, [35, 70, 175, 500, 1100, 1300, 1500], 200, "Bleu foncé"), Taxe(100), Property("La Paix", 400, [50, 100, 200, 600, 1400, 1700, 2000], 200, "Bleu foncé")]


groupe2 = ["Marron", "Bleu foncé"]
groupe3 = ["Bleu clair", "Rose", "Orange", "Rouge", "Jaune", "Vert"]

Marron_maisons = {} #contiendra la propriété et le nombre de maisons
Bleu_clair_maisons = {}
Rose_maisons = {}
Orange_maisons = {}
Rouge_maisons = {}
Jaune_maisons = {}
Vert_maisons = {}
Bleus_foncé_maisons = {}

liste_dicos = [Groupe_dico("Marron", Marron_maisons), Groupe_dico ("Bleu clair", Bleu_clair_maisons), Groupe_dico("Rose", Rose_maisons), Groupe_dico("Orange", Orange_maisons), Groupe_dico("Rouge", Rouge_maisons), Groupe_dico("Jaune", Jaune_maisons), Groupe_dico("Vert", Vert_maisons), Groupe_dico("Bleu foncé", Bleus_foncé_maisons)] # permet d'ajouter les propriétés aux dicos (inutile pour le jeu en lui même)

for x in liste_dicos:
    for y in liste_prop : # parcours les propriétés et si elle correspond, ajoutée au dictionnaire avec valeur de maisons 0
        if y.__class__.__name__ == "Property" and x.name == y.groupe :
            x.dico[y.name] = 0

dico_groupes = {"Marron": Marron_maisons, "Bleu clair": Bleu_clair_maisons, "Rose": Rose_maisons, "Orange": Orange_maisons, "Rouge": Rouge_maisons, "Jaune": Jaune_maisons, "Vert": Vert_maisons, "Bleu foncé": Bleus_foncé_maisons} # permet d'accéder aux dicos de groupe via le nom d'une propriété de ce groupe

tout = ["Marron", "Bleu clair", "Rose", "Orange", "Rouge", "Jaune", "Vert", "Bleu foncé"]
renta_décroissante = ["Orange", "Bleu clair", "Rose", "Rouge", "Jaune", "Bleu foncé", "Marron", "Vert"] # sur la base de mes données pour 5 maisons

niveaux_agressivité = [0, 1, 2] # 0 : cherche uniquement à se faire un groupe; 1: si l'adversaire a acheté un groupe qu'il voulait, cherche à l'empêcher de faire le groupe tout en changeant d'objectif de groupe; 2: tout en ayant un objectif de groupe, cherche à gener l'adversaire, 3: chercher uniquement à gener l'adversaire