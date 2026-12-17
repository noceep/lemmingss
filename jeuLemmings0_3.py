# Programme de jeu de Lemmings en programmation orientée objet.
# Auteur : Claude CHEVALIER-GALLAIS
# Date : 27/09/2020
maps = ["grotte_1.txt", "grotte_2.txt"]     
class Case:
    """
    Objet définissant une Case de la grille.
    2 attributs :
    terrain, qui représente la nature du terrain : "#" : mur, " " libre
    et "O" sortie.
    lem contient le lemming présent dans cette case.
    Méthodes : outre le constructeur et  l'afficheur, on définit une méthode
    libre qui retourne si la case est libre, et les méthodes departCase et arriveCase
    qui definit les actions à réaliser pour qu'un lemming quitte une case ou y arrive
    """
    def __init__(self, caractere=" "):
        """
        Constructeur
        """
        self.terrain = caractere
        self.lem = None
        self.terrainAmovible = "&" if caractere == "&" else None
        
    def __str__(self):
        """
        Affiche le terrain ou le lemming avec sa direction
        """
        if self.lem == None:
            return self.terrain
        else:
            return str(self.lem)
    
    def libre(self):
        """
        Retourne True si la case peut contenir un nouveau lemming
        (ni un mur, ni déjà occupée)
        >>> c=Case()
        >>> c.libre()
        True
        >>> d=Case("#")
        >>> d.libre()
        False
        """
        if self.terrain == "#" or self.terrain == "&" or self.lem != None:
            return False
        else:
            return True
        
    def departCase(self):
        """
        Faire quitter la case à un lemming
        """
        self.lem = None
        
    def arriveeCase(self,lemming):
        """
        Etudie la case d'arrivée. Si c'est 0 on détruit le lemming,
        sinon, on le met sur la case d'arrivée. 
        """
        if self.terrain =="O":
            lemming.sort()
        else:
            self.lem = lemming
    def murAmovible(self):
        """
        Retourne True ou False pour savoir si le mur est amovible.
        Un mur amovible est un mur qui disparait et réapparait tout les deux tours.
        """
        return self.terrainAmovible is not None

    def basculeMurAmovible(self):
        """
        Ouvre ou ferme un mur amovible.
        """
        if self.terrainAmovible is not None:
            if self.terrain == "&":
                self.terrain = " "
            else:
                self.terrain = "&"
            
        

class Lemming:
    """
    Objet lemming : 4 attributs :
    j : attache le lemming à la classe jeu en cours
    li, col: indique la ligne et la colonne où se trouve le lemming
    dir : indique la direction du lemming
    Méthodes : constructeur et afficheur
    déplacement indiqe si le lemming peut se déplacer dans la case (ligne, colonne)
    et le fait
    action : regarde si le lemming peut avancer et tomber, avancer, ou se retourner
    sort : sortir du jeu
    
    """
    def __init__(self, jeu, ligne, colonne):
        """
        Constructeur
        """
        self.j = jeu
        self.li = ligne
        self.col = colonne
        self.dir = 1
        
    def __str__(self):
        """
        Affiche le lemming
        """
        if self.dir == 1:
            return ">"
        else:
            return "<"
        
    def __repr__(self):
        return str(( self.li, self.col, self.dir))
        
    def deplacement (self, ligne, colonne):
        """
        deplace le lemming sur la case (ligne, colonne).
        
        """
        self.j.grotte[self.li][self.col].departCase()
        self.j.grotte[ligne][colonne].arriveeCase(self)
        #self.li=ligne
        #self.col = colonne
        
    
    def action(self):
        """
        Regarde si la case à coté est libre, puis si le lemming tombe sinon
        il se retourne.
        """
        if self.j.grotte[self.li][self.col + self.dir].libre():
            ligneDestination = self.li
            while self.j.grotte[ligneDestination +1][self.col + self.dir].libre():
                ligneDestination = ligneDestination+1
            self.deplacement(ligneDestination, self.col+ self.dir)
            self.li = ligneDestination
            self.col = self.col + self.dir           
        else:
            self.dir= -self.dir
            
    def sort(self):
        """
        Sort le lemming du jeu en l'effaçant de la liste des lemmings. 
        """
        self.j.lemmings.remove(self)

            
      
class Jeu:
    """
    Objet jeu
    2 attributs :
    Une grotte qui est une matrice de cases chargée par lecture d'un fichier texte
    une liste des lemmings en jeu
    méthodes :
    affiche : affiche l'ensemble de la carte et les lemmings
    tour : déplace tous les lemmings une fois et lance affiche
    demarre : boucle infinie scurttant les actions au clavier
    """
    def __init__ (self, nom_de_carte):
        carte = open(nom_de_carte, "r")
        self.grotte = [[Case(char) for char in ligne
                        if char != "\n" ]for ligne in carte.readlines()]
        carte.close
        self.lemmings = []
        self.nombreTours = 0
        
    def __repr__ (self):
        return str(self.lemmings)
    
    def affiche(self):
        """
        Affiche la grille complète.
        
        """
        for ligne in self.grotte:
            for case in ligne:
                print(case, end= '')
            print()
        print('\n')
        
    def tour(self):
        """
        Fait agir chaque lemming un par un
        """
        self.nombreTours = self.nombreTours + 1
        if self.nombreTours % 2 == 0:
            for ligne in self.grotte:
                for case in ligne:
                    case.basculeMurAmovible()

        for lem in self.lemmings:
            lem.action()
        #self.affiche()
        
    def ajoute_lemming(self):
        if self.grotte[0][0].libre():
            lem = Lemming(self, 0, 0)
            self.lemmings.append(lem)
            self.grotte[0][0].arriveeCase(lem)
        
    def demarre(self):
        """
        Permet les commandes de l'utilisateur
        Boucle infinie
        q : Quitter le jeu
        l : Ajouter un lemming
        b : Bouger les lemmings
        """
        #self.affiche()
        cmd =" "
        while cmd != "q" and cmd != "Q":
            if cmd == "l" or cmd == "L":
                self.ajoute_lemming()
                self.affiche()
            elif cmd == "1" or cmd == "2":
                self.__init__(maps[int(cmd)-1])
                self.affiche()
            elif cmd == "": # cmd == "" -> Touche Entrée
                self.tour()
                self.affiche()
            elif cmd == "e" or cmd == "E":
                self.affiche()
            elif cmd == "help" or cmd == "HELP":
                print("Voici les commandes du jeu:")
                print("- L : ajouter un lemming, Entrer : bouger les lemmings")
                print("- Q : quitter le jeu, 1 ou 2 : changer de carte")
                print("Appuyer sur E pour continuer votre partie.")
            cmd = input("Entrez une commande (Tapez help pour voir les commandes) : ")
        
        
print("Bienvenue dans Adventure Lemmings ! Voici les commandes du jeu pour commencer:")
print("- L : ajouter un lemming, Entrer : bouger les lemmings")
print("- Q : quitter le jeu, 1 ou 2 : changer de carte")
print("Appuyer sur E pour commencer une partie !")
jeu=Jeu(maps[0])
jeu.demarre()                
        
        
    

























# Pour les tests :
if __name__=="__main__":
    import doctest
    doctest.testmod()
