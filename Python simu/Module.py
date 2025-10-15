import random
import time
from collections import deque

# ------------ Définition de fonctions

def achat_prop(propriété, joueur, groupe2, groupe3, dico_groupes):
    joueur.depl_prop += 1
    if (joueur.money-propriété.price) > 200 : # vérifier le budget du joueur
        propriété.owner = joueur
        print(joueur.name, "achète", propriété.name)
        joueur.bought.append(propriété)
        joueur.money -= propriété.price

        nbre_groupe = 0 # à chaque passage on reparcourt toutes les propriétés que le joueur possède et on actualise ses loyers
        for prop in joueur.bought : # BOUCLE 1 comptage de groupes
            if prop.groupe == propriété.groupe :
                nbre_groupe +=1

        if propriété.groupe in groupe2 and nbre_groupe == 2: # BOUCLE 2 : gestion groupes totaux
            for prop in joueur.bought :
                if prop.groupe == propriété.groupe:
                    prop.groupe_tot = True
        elif propriété.groupe in groupe3 and nbre_groupe == 3:
            for prop in joueur.bought :
                if prop.groupe == propriété.groupe:
                    prop.groupe_tot = True
    else:
        joueur.depl_enchere += 1


def gestion_maisons(joueur, dico_groupes) : # BOUCLE 3 : achat de maisons (parcours de dictionnaire pour vérifier que la règle d'achat des maisons est respectée)
    for prop1 in joueur.bought: 
        uniforme = False
        if prop1.__class__.__name__ == "Property":
            if prop1.groupe_tot == True: # démarrage de la décision de maisons si le groupe est total
                compte_noms = 0
                compte_uniforme = 0
                
                for nom_prop2 in dico_groupes[prop1.groupe]: #parcourt le dico du groupe de la propriété

                    maisons_prop1 = dico_groupes[prop1.groupe][prop1.name]
                    maisons_prop2 = dico_groupes[prop1.groupe][nom_prop2]

                    if prop1.name != nom_prop2 and maisons_prop1 == (maisons_prop2 - 1) or maisons_prop1 == maisons_prop2 : # vérifie la règle d'uniformité des maisons
                        compte_uniforme +=1 
                    compte_noms += 1

                if compte_uniforme == compte_noms: # achète une maison sur la propriété si l'uniformité est respectée
                    uniforme = True

                    if prop1.maisons < 5: # borne le nombre de maisons à 5 et vérifie que le joueur a bien le budget
                        if (joueur.money - prop1.prix_maison) > 200:
                            prop1.maisons += 1
                            joueur.money -= prop1.prix_maison

                            if prop1.maisons == 5: # différencie hotels et maisons chez le joueur à cause des travaux
                                joueur.hotels += 1
                                print(joueur.name, "achète 1 hôtel sur", prop1.name)
                            else:
                                joueur.maisons += 1
                                print(joueur.name, "achète", 1, "maisons sur", prop1.name,". Il possède", joueur.money)
                                print("Nombre de maisons total sur", prop1.name, ":", prop1.maisons)

                            dico_groupes[prop1.groupe][prop1.name] += 1 # ajoute une maison dans le dictionnaire de groupe

            prop1.gestion(prop1.maisons, uniforme) # actualisation des loyers dans toutes les propriétés achetées


def achat_gare (propriété, joueur):
    joueur.depl_prop +=1
    if joueur.money >= propriété.price : # vérifier le budget du joueur (achete des qu'il peut)
        propriété.owner = joueur
        print(joueur.name, "achète", propriété.name)
        joueur.bought.append(propriété)
        joueur.money -= propriété.price

        gares = [] # à chaque passage on reparcourt toutes les propriétés que le joueur possède et on actualise ses loyers
        for prop in joueur.bought :
            if prop.__class__.__name__ == "Gare" : # change le prix de chaque gare
                gares.append(prop)
            for gare in gares:
                gare.gestion(len(gares))
    else:
        joueur.depl_enchere += 1
def achat_service (propriété, joueur, ampoule, robinet):
    joueur.depl_prop += 1
    if joueur.money >= propriété.price : # vérifier le budget du joueur (achete dès qu'il peut)
        propriété.owner = joueur
        print(joueur.name, "achète", propriété.name)
        joueur.bought.append(propriété)
        joueur.money -= propriété.price

        nbre_groupe = 0
        for prop in joueur.bought :
            if prop.__class__.__name__ == "Service":
                if prop.groupe == propriété.groupe :
                    nbre_groupe +=1
        if nbre_groupe == 2:
            ampoule.mult = 10
            robinet.mult = 10
    else:
        joueur.depl_enchere +=1

def paiement_loyer_classique(propriété, joueur, spe, temps):
    if spe:
        joueur.money -= propriété.loyer_actuel*2
        propriété.owner.money += propriété.loyer_actuel*2
        print(joueur.name,"est sur", propriété.name, "et paye le loyer spécial", propriété.loyer_actuel*2)
        if temps:
            time.sleep(2)
    else:
        joueur.money -= propriété.loyer_actuel
        print(propriété.name, "possédée par", propriété.owner.name)
        propriété.owner.money += propriété.loyer_actuel
        print(joueur.name,"est tombé sur", propriété.name, "et a perdu", propriété.loyer_actuel)
        if temps:
            time.sleep(2)

def paiement_loyer_service(service, joueur, des, spe, temps):
    if spe:
        joueur.money -= 10*des
        service.owner.money += 10*des
        print(joueur.name,"est sur", service.name, "et paye le loyer spécial", 10*des)
        if temps:
            time.sleep(2)
    else:
        joueur.money -= service.mult*des
        service.owner.money += service.mult*des
        print(joueur.name,"est tombé sur", service.name, "et a perdu", service.mult*des)
        if temps:
            time.sleep(2)

def gestion_prison(joueur, temps): # payer ou carte pas prise en comptes
    de1, de2 = joueur.roll_dice()
    joueur.compte_tours_prison += 1
    if de1 == de2:
        if joueur.compte_tours_prison <= 3: # si réussit le double en 3 tours ou moins, libéré  
            print(joueur.name, "a fait 1 double au bout de", joueur.compte_tours_prison, "tours donc il est libre")
            joueur.prison = False
            joueur.compte_tours_prison = 0
            return (de1 + de2)
    else: # ne fait rien si le nombre de tours n'est pas de 3. Si il ne fait pas le double au 3eme tour, doit payer pour partir
        if joueur.compte_tours_prison == 3:
            joueur.money -= 50
            print(joueur.name, "n'a pas fait de double au", joueur.compte_tours_prison, "eme tour", ". Il paye")
            joueur.prison = False
            joueur.compte_tours_prison = 0
            return (de1 + de2) # "utilisez votre dernier lancer de dés pour déplacer votre pion"
            
def controle_ajout (liste_joueurs, joueur, ajout): # vérfie qu'il y a assez de billets dans la banque, si oui ajoute la somme au joueur
    somme = 0
    for x in liste_joueurs: # calcule la somme totale en jeu
        somme += x.money
    if somme + ajout <= 21130: # le nombre de billets dans la banque au départ
        joueur.money += ajout

def action_post_cc (propriété, joueur, groupe2, groupe3, dico_groupes, ampoule, robinet, achat_prop, achat_gare, achat_service, paiement_loyer_classique, paiement_loyer_service, depl, spe, temps): # forcé de déplacer classiquement vers propriété ou gare
    if propriété.__class__.__name__ == "Property": #GESTION 1: propriétés
        if propriété.owner == None:
            achat_prop(propriété, joueur, groupe2, groupe3, dico_groupes)
            joueur.prop_graphe.append(joueur.prop_graphe[len(joueur.prop_graphe)-1] + 1)
            joueur.ajout_prop_graphe = False
        elif propriété.owner != joueur: #paye le loyer au possesseur de la propriété
            paiement_loyer_classique(propriété, joueur, spe, temps)

    elif propriété.__class__.__name__ == "Gare": # GESTION 1.5 gares
        if propriété.owner == None:
            achat_gare(propriété, joueur)
            joueur.prop_graphe.append(joueur.prop_graphe[len(joueur.prop_graphe)-1] + 1)
            joueur.ajout_prop_graphe = False
        elif propriété.owner != joueur: #paye le loyer au possesseur de la propriété
            paiement_loyer_classique(propriété, joueur, spe, temps)

    elif propriété.__class__.__name__ == "Service": # GESTION 2 : COMPAGNIE SERVICE PUBLIC
        if propriété.owner == None:
            achat_service(propriété, joueur, ampoule, robinet)
            joueur.prop_graphe.append(joueur.prop_graphe[len(joueur.prop_graphe)-1] + 1)
            joueur.ajout_prop_graphe = False
        elif propriété.owner != joueur: # paye le loyer au possesseur de la propriété
            paiement_loyer_service(propriété, joueur, depl, spe, temps)

def travaux (joueur, carte):
    if carte == "Chance":
        joueur.money -= (25*joueur.maisons + 100*joueur.hotels)
        print(joueur.name, "possède", joueur.maisons, "maisons et ", joueur.hotels, "hotels. Il a donc payé", (25*joueur.maisons + 100*joueur.hotels))
    if carte == "Commu":
        joueur.money -= (40*joueur.maisons + 115*joueur.hotels)
        print(joueur.name, "possède", joueur.maisons, "maisons et ", joueur.hotels, "hotels. Il a donc payé", (40*joueur.maisons + 115*joueur.hotels))