import Module as cl

import matplotlib.pyplot as plt
import numpy as np
import random
import time
from math import *

class Monopoly :
    def __init__(self, players, data):
        self.plateau = data.liste_prop
        self.players = players
        self.nbre_joueurs = len(players)
    def play(self, data):
        round_count = 0
        replay = False
        replayer = None
        analyse = False
        analyse_graphe = False
        victoire = 0
        while True:
            for player in self.players:
                depl_pris = 0
                if replay: # règle du double dé
                    if player != replayer: # parcourt la boucle dans le vide jusqu'à retomber sur le joueur voulu
                        continue # stoppe l'itération actuelle et passe à la suivante
                    else:
                        player.ajout_prop_graphe = True
                        replay = False
                        print(player.name, "est de retour")
                        pass

                round_count += 1 # fonctionne car le continue fait que le tour n'est pas compté quand la boucle tourne dans le vide

                if player.prison == True:
                    print(player.name, "est en prison")
                    #time.sleep(0.2)
                    player.ajout_prop_graphe = True
                    depl_pris = cl.gestion_prison(player, analyse)

                if player.prison == False:
                    de1, de2 = player.roll_dice() # GESTION 0 déplacement
                    depl = de1 + de2
                    if depl_pris != 0: # si il sort de prison en ayant tiré des dés, c'est cette somme qui est utilisée
                        depl = depl_pris
                        print(player.name, "a utilisé le score des dés de la prison pour se déplacer. Score: ", depl)
                        #time.sleep(5)

                    player.move(depl)
                    somme = player.position + depl

                    if de1 == de2: # gestion double dé
                        print(player.name, "a fait un double !")
                        if player.compte_double < 3:
                            player.compte_double += 1
                            replay = True
                            replayer = player # la boucle va tourner dans le vide jusqu'à retomber sur player
                        if player.compte_double == 3:
                            print(player.name, "a fait 3 doubles. Direction la prison")
                            replay = False
                            player.position = 10
                            player.prison = True
                            player.compte_double = 0
                    else: # si il fait pas de double, réinitialise le compteur.
                        player.compte_double = 0

                    if (somme)//40 != 0:
                        cl.controle_ajout(self.players, player, (somme//40)*200)
                        print(player.name, "est passé par la case départ.", "Il possède", player.money)

                    current_property = self.plateau[player.position]

                    #---- Bloc "achat et loyer". Possible à synthétiser à l'aide d'action_post_cc, mais au moins on voit ce qu'il se passe. La gestion des maisons et du changement de stratégie lié à ça se fait à la fin du tour/de la boucle
                    if current_property.__class__.__name__ == "Property": # GESTION 1: propriétés

                        if current_property.owner == None:

                            if player.strategie(current_property) == "Achat": # application de la stratégie, et si player achète la propriété, l'autre réagit potentiellement
                                player.reaction_adversaire(self.players, current_property) # si le joueur vient d'acheter une propriété que d'autre joueurs ciblaient, réaction de ces joueurs (utilisatoin de switch_strategie sur ces joueurs)

                        elif current_property.owner != player: # paye le loyer au possesseur de la propriété
                            cl.paiement_loyer_classique(current_property, player, False, analyse)
                        

                    elif current_property.__class__.__name__ == "Gare": # GESTION 1.5 gares
                        if current_property.owner == None:
                            cl.achat_gare(current_property, player)
                            player.prop_graphe.append(player.prop_graphe[len(player.prop_graphe)-1] + 1)
                            player.ajout_prop_graphe = False
                        elif current_property.owner != player: #paye le loyer au possesseur de la propriété
                            cl.paiement_loyer_classique(current_property, player, False, analyse)

                    elif current_property.__class__.__name__ == "Service": # GESTION 2 : COMPAGNIE SERVICE PUBLIC
                        if current_property.owner == None:
                            cl.achat_service(current_property, player, data.ampoule, data.robinet)
                            player.prop_graphe.append(player.prop_graphe[len(player.prop_graphe)-1] + 1)
                            player.ajout_prop_graphe = False
                        elif current_property.owner != player: # paye le loyer au possesseur de la propriété
                            cl.paiement_loyer_service(current_property, player, depl, False, analyse)
                
                    # ------ Bloc "pioche"
                    elif current_property.__class__.__name__ == "Commu": # GESTION 3 COMMU ET CHANCE. Seulement argent et déplacements
                        pioche = current_property.gestion()
                        if pioche in data.commu_gains:
                            cl.controle_ajout(self.players, player, data.commu_dico[pioche])
                        elif pioche in data.commu_pertes:
                            player.money -= data.commu_dico[pioche]
                        elif pioche in data.commu_déplacements: # prison ou case départ
                            player.position = data.commu_dico[pioche]
                            if data.commu_dico[pioche] == 0:
                                cl.controle_ajout(self.players, player, 200)
                            if data.commu_dico[pioche] == 10:
                                player.position = 10
                                player.prison = True
                        elif pioche == "Anniversaire":
                            for x in self.players: # chaque joueur donne 10 au joueur actuel
                                if x != player:
                                    x.money -= 10
                                    player.money += 10
                        elif pioche == "Sortie gratuite": # donc inutile de le mettre dans le dico
                            player.sortie = True
                        elif pioche == "Travaux":
                            cl.travaux(player, "Commu")
                        print(player.name, "a pioché", pioche)

                    elif current_property.__class__.__name__ == "Chance":
                        pioche = current_property.gestion()
                        if pioche in data.chance_gains:
                            cl.controle_ajout(self.players, player, data.chance_dico[pioche])
                        elif pioche in data.chance_pertes:
                            player.money -= data.chance_dico[pioche]

                        elif pioche in data.chance_déplacements_classiques:
                            if data.chance_dico[pioche] < 0: # reculer de 3 cases
                                player.position -= data.chance_dico[pioche]
                                prop_force = self.plateau[player.position]
                                cl.action_post_cc(prop_force, player, data.groupe2, data.groupe3, data.dico_groupes, data.ampoule, data.robinet, cl.achat_prop, cl.achat_gare, cl.achat_service, cl.paiement_loyer_classique, cl.paiement_loyer_service, depl, False, analyse)
                            elif data.chance_dico[pioche] == 0: # aller à la case départ
                                player.position = 0
                                cl.controle_ajout(self.players, player, 200)
                            elif data.chance_dico[pioche] == 10: # aller en prison
                                player.position = 10
                                player.prison = True
                            else: 
                                if player.position > data.chance_dico[pioche] or data.chance_dico[pioche] == 0: # si passe par la case départ en allant à la propriété
                                    cl.controle_ajout(self.players, player, 200)
                                player.position = data.chance_dico[pioche] # déplacement forcé
                                prop_force = self.plateau[player.position]
                                cl.action_post_cc(prop_force, player, data.groupe2, data.groupe3, data.dico_groupes, data.ampoule, data.robinet, cl.achat_prop, cl.achat_gare, cl.achat_service, cl.paiement_loyer_classique, cl.paiement_loyer_service, depl, False, analyse) # gère l'achat/le loyer
        
                        elif pioche in data.chance_déplacements_doubles:
                            print(player.name, "a pioché", pioche, "et paye 2 fois le loyer")
                            distances = [abs(x-player.position) for x in data.chance_dico[pioche]] # liste des distances entre le joueur et les gares/les compagnies de service public
                            rang_min = distances.index(min(distances)) # on prend le rang du min de distances
                            player.position = data.chance_dico[pioche][rang_min] # position du joueur devient la position de la propriété correspondant à ce min
                            print(player.name, "s'est déplacé vers la propriété de position", data.chance_dico[pioche][rang_min])

                            prop_force = self.plateau[player.position]
                            print("prop_force est de nom:", prop_force.name)
                            cl.action_post_cc(prop_force, player, data.groupe2, data.groupe3, data.dico_groupes, data.ampoule, data.robinet, cl.achat_prop, cl.achat_gare, cl.achat_service, cl.paiement_loyer_classique, cl.paiement_loyer_service, depl, True, analyse) # l'argument spe actionne les loyers spéciaux
                            #time.sleep(2)

                        elif pioche == "Admin":
                            for x in self.players: # verse 50 à chaque joueur
                                if x != player:
                                    player.money -= 50
                                    x.money += 50
                                    
                        elif pioche == "Sortie gratuite":
                            player.sortie = True
                        elif pioche == "Travaux":
                            cl.travaux (player, "Chance")                       
                        
                        print(player.name, "a pioché", pioche)
                    
                    # ----- Bloc autres
                    elif current_property.__class__.__name__ == "Taxe": # GESTION 4 TAXES
                        player.money -= current_property.tarif
                        print(player.name, "est taxé de", current_property.tarif)

                    elif current_property.__class__.__name__ == "Prison": # GESTION 5 PRISON
                        print(player.name, "est tombé sur la prison")
                        player.position = 10 # ok pour la case départ car utilise pas la méthode move 
                        player.prison = True

                    else: # cas des cases de classe neutre
                        pass
                    
                cl.gestion_maisons(player, data.dico_groupes) # gestion systématique des maisons à la fin du tour
                if player.verif_switch_strategie() != False : # si le joueur a 3 maisons sur chaque propriété d'un groupe qu'il ciblait. Le print qui s'affiche 2 fois est du à cet appel
                    groupes_3maisons = player.verif_switch_strategie()
                    for groupe in groupes_3maisons: # parcours de la liste groupes_3maisons
                        if groupe in player.groupes_cibles: # on le supprime de groupes_cibles que si il y est. Important à vérifier car verif_strategie reparcourt tout groupes_cibles_completes, même si ils ont déjà été supprimés de groupes_cibles
                            player.switch_strategie(groupe) # pour chaque groupe on le supprime de groupes_cibles et on le remplace par un autre de la liste de rentabilité
                    # ça marche bien : le joueur continue à acheter les maisons même si sa stratégie a changé, car on a séparé la gestion_maisons de l'achat de propriétés
                    # il y aura achat de maison que si argent_joueur - prix_maison > 200
                            
                    #-------
                print(player.name, "possède", player.money)
                player.argent_graphe.append(player.money) # on ajoute l'argent du joueur à une liste

                if player.ajout_prop_graphe : # si il a rien acheté, on ajoute au graphe le même nombre de propriété que le joueur avait avant d'entamer son tour
                    player.prop_graphe.append(player.prop_graphe[len(player.prop_graphe)-1])

                if player.money <= 0:
                    if player.name != "Joueur 1":
                        victoire = 1
                    scores = []
                    for joueur in self.players: # dernière boucle pour voir à quel point chaque joueur a atteint son objectif initial de groupes. 
                        if len(joueur.groupes_cibles_init) != 0 :
                            compte = 0
                            for groupe_cible in joueur.groupes_cibles_init:
                                for groupe_cible_complete in joueur.groupes_cibles_completes:
                                    if groupe_cible == groupe_cible_complete:
                                        compte += 1
                            scores.append(compte/len(joueur.groupes_cibles_init)) # score caractérise si le joueur a atteint son objectif ou pas
                        else:
                            scores.append(1) # un joueur qui cherche à tout acheter achète au moins une propriété

                    couple_graphe_argent = [self.players[0].argent_graphe, self.players[1].argent_graphe] # nécessaire de le définir avant de retirer le joueur de la liste de joueurs
                    print("Proportion d'objectif atteinte par J1 :", scores[0], "Proportion pour J2 :")
                    return [round_count/self.nbre_joueurs, analyse_graphe, couple_graphe_argent, scores, victoire] # appelé "retour" dans la boucle principale
                if round_count == 1000:
                    print("On commence le 1001eme lancer")
                    time.sleep(2)


#------------------------- Execution répétée de parties + graphiques :
import Objets as data
import importlib


win_joueur1 = 0
win_min_J1_obj = 0
win_max_J1_obj = 0
win_min_J2_obj = 0
win_max_J2_obj = 0

loose_joueur1_obj = 0
loose_joueur2_obj = 0

matrice_victoire = [] # ici, on ne tient compte que des victoires de J1, les victoires de J2 étant l'évènement complémentaire
matrice_score = [[], []]

def partie_unique (strat1, strat2, donnees, agr1, agr2): # agr = agressivité
    global win_joueur1
    global win_min_J1_obj
    global win_max_J1_obj
    global win_min_J2_obj
    global win_max_J2_obj

    player1 = donnees.Player("Joueur 1", strat1, agr1)
    player2 = donnees.Player("Joueur 2", strat2, agr2)
    ordre_passage = [player1, player2]
    game = Monopoly(ordre_passage, donnees)
    retour = game.play(donnees)
    win_joueur1 += retour[4] # ajouter 0 si le joueur 1 n'a pas gagné, 1 si le joueur a gagné
    matrice_score[0].append(retour[3][0])
    matrice_score[1].append(retour[3][1])
    if retour[4] != 0:
        matrice_victoire.append(1)
    else:
        matrice_victoire.append(0)

    # si le perdant n'est pas J1, retour[4] vaut 1, c'est à dire si J1 gagne, retour vaut 1
    if 0 < retour[3][0] and retour[4] != 0 : # si le joueur 1 a rempli partiellement son objectif ET a gagné (retour[4] vaut 1 si joueur 2 a perdu)
        win_min_J1_obj += 1
    if retour[3][0] == 1 and retour [4] != 0: # si le joueur 1 a rempli son objectif ET a gagné
        win_max_J1_obj += 1

    if 0 < retour[3][1] and retour[4] == 0 : # si le joueur 2 a rempli partiellement son objectif ET a gagné.
        win_min_J2_obj += 1
    if retour[3][1] == 1 and retour [4] == 0: # si le joueur 2 a rempli son objectif ET a gagné
        win_max_J2_obj += 1

iterations = 1000
strat1 = []
strat2 = ["Gares"]

for i in range (iterations):
    data = importlib.reload(data) # il faut importer le module à chaque itération, car c'est lors de l'import que les propriétés sont créées. Sinon c'est mauvais : les propriétés gardent un propriétaire, alors que les joueurs eux ont été réinitialisés.
    partie_unique(strat1, strat2, data, 0, 0) # obligé de donner le module en argument
    print(i+1, "eme partie terminée")
    #time.sleep(0.2)

print("Sur", iterations, "parties, w(J1) = ", win_joueur1/iterations ," imin(J1) =", win_min_J1_obj/win_joueur1, " imax(J1) =", win_max_J1_obj/win_joueur1)
print("Sur", iterations, "parties, w(J2) = ", (iterations-win_joueur1)/iterations ," imin(J2) =", win_min_J2_obj/(iterations-win_joueur1), "imax(J2) =", (win_max_J2_obj/(iterations-win_joueur1)))