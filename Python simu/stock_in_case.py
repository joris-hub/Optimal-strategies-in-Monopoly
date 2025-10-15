# analyse des résultats (voir si les victoires de J1 correpondent à des moments où J1 avait plus rempli son objectif que J2, pareil pour les défaites)
'''victoire_obj1_sup_obj2 = 0
défaite_obj1_inf_obj2 = 0
n_victoires1 = 0
n_defaites1 = 0

for i in range (iterations):
    if matrice_victoire[i] == 1:
        n_victoires1 += 1
        if matrice_score[0][i] > matrice_score[1][i] :
            victoire_obj1_sup_obj2 += 1
    if matrice_victoire[i] == 0:
        n_defaites1 += 1
        if matrice_score[0][i] < matrice_score[1][i] :
            défaite_obj1_inf_obj2 += 1    

print("Sur", iterations, "parties, J1 en a gagné", n_victoires1, "dont", victoire_obj1_sup_obj2, "correspondent à un objectif de groupes mieux atteint que J2")
print("Sur", iterations, "parties, J1 en a perdu", n_defaites1, "dont", défaite_obj1_inf_obj2, "correspondent à un objectif de groupes moins atteint que J2")'''

'''def partie_unique_graphe (strat1, strat2): # on mettra toujours une stratégie qui semble optimale du côté du joueur1 ERREUR CAR BIAISE L EXPERIENCE
    player1 = data.Player("Joueur 1", strat1, 0)
    player2 = data.Player("Joueur 2", strat2, 0)
    ordre_passage = [player1, player2] # attention, le code est prévu pour supprimer les éléments de cette liste lorsqu'un des joueurs est ruiné. Mais pour s'en servir au mieux (légende du graphe) on met en suspens cette fonctionnalité
    game = Monopoly(ordre_passage)
    retour = game.play()

    # tracé de l'argent des 2 joueurs
    ordonnees = retour[2]
    abscisses1 = np.arange(len(ordonnees[0]))
    abscisses2 = np.arange(len(ordonnees[1]))
    
    plt.plot(abscisses1, ordonnees[0], label = ordre_passage[0].name)
    plt.plot(abscisses2, ordonnees[1], label = ordre_passage[1].name)
    plt.xlabel("Tour")
    plt.ylabel("Argent")
    plt.legend()
    plt.show()

#partie_unique(["Orange", "Bleu clair"], ["Orange", "Bleu clair"])



tours = []
abscisses = []'''

# tracé du graphe de l'évolution de l'argent/des props des deux joueurs

'''for i in range (20):
    player1 = cl.Player("Joueur 1")
    player2 = cl.Player("Joueur 2")
    game = Monopoly([player1, player2])
    ordonnees = game.play() 

    abscisses1 = np.arange(len(ordonnees[0]))
    print(abscisses1)

    abscisses2 = np.arange(len(ordonnees[1]))
    print(abscisses2)
    time.sleep(2)
    plt.scatter(abscisses1, ordonnees[0], label = "Joueur 1")
    plt.scatter(abscisses2, ordonnees[1], label = "Joueur 2")
    plt.xlabel("Tours")
    plt.ylabel("Nbre de props")
    plt.legend()

    plt.show()'''

# Analyse des parties longues
'''temps = []

for i in range (100):
    player1 = data.Player("Joueur 1", ["Orange"]) # là où on pourra décider des stratégies
    player2 = data.Player("Joueur 2", ["Bleu clair"])
    game = Monopoly([player1, player2])
    retour = game.play()
    if retour[1] :
        # tracé de l'argent des 2 joueurs, dans le cas d'une partie longue (ou à défaut, de la dernière partie)
        ordonnees = retour[2]
        abscisses1 = np.arange(len(ordonnees[0]))
        abscisses2 = np.arange(len(ordonnees[1]))

        plt.plot(abscisses1, ordonnees[0], label = "Joueur 1")
        plt.plot(abscisses2, ordonnees[1], label = "Joueur 2")
        plt.xlabel("Tour")
        plt.ylabel("Argent")
        plt.legend()
        plt.show()
    tours.append(retour[0]) # avant game renvoyait round_count/self.nbre_joueurs
    abscisses.append(i+1)
    print(i+1, "eme partie terminée, elle a duré", tours[i], "tours soit", tours[i]/(60), "heures en considérant que chaque joueur met 1 min à jouer")
    temps.append(tours[i]/(60))
    #time.sleep(2)'''


    
'''# tracé du temps en fonction des parties
parties = np.arange(len(temps))
plt.scatter(parties, temps)
plt.xlabel("Partie")
plt.ylabel("Temps en h")
plt.show()'''

# tracé de la durée d'une partie en tours, et de la moyenne en tours par dessus (barre horizontale)
'''moyenne = sum(tours)/len(tours)
fig = plt.figure()
plt.axhline(y=moyenne, color='r', linestyle='-')
plt.axhline(y = 5, color = 'black', linestyle = '--')
plt.bar(abscisses, tours, 0.02, color = 'b') # chiffre = largeur des bâtons
plt.savefig('Graphe_test.png')
plt.show()'''


# ------------------------------
# Dans reaction_adversaire :

'''                else: # PARTIE OBSERVATION
                    if player.agressivité == 2: # partie observation de la stratégie 2 (et non pas réaction, celle-ci est dans switch strategie)
                        if len(player.groupes_gene) == 0: #un seul groupe de gene autorisé
                            player.groupes_gene.append(property.groupe)
                            print(player.name, "gène l'autre en cherchant à acheter", player.groupes_gene)
                            #time.sleep(2)
                    
                    if player.agressivité == 3:
                        if len(player.groupes_cibles) > 0:
                            player.groupes_cibles.pop(0) # on retire le premier d'abord (initialement, on rentrera les groupes par ordre décroissant de préférence)
                            print(player.groupes_cibles)
                        if property.groupe not in player.groupes_gene:
                            player.groupes_gene.append(property.groupe)
                        print(player.name, "agresse en cherchant à acheter", player.groupes_gene)
                        #time.sleep(2)'''

# dans gestion prison :

'''     if joueur.sortie:
        joueur.sortie = False
        joueur.prison = False
        print("Fin de la GAV de", joueur.name)
        
        de1, de2 = joueur.roll_dice() # déplacement après avoir utilisé la carte
        return (de1 + de2)
    if joueur.money > 200 : # valeur de 200 à adapter suivant les tactiques
        joueur.money -=50
        joueur.prison = False
        print("Fin de la GAV de", joueur.name)
        return 0
    else: # si n'a pas l'a carte ou n'a pas le budget :'''